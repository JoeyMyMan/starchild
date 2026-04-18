#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""
Created on 2021-08-06 11:19

@author: CLB-Tianyi
@description: Server to get input and return prediction

"""
import io
import os
import sys
import base64
from PIL import Image
from flask import Flask, request, jsonify
from flask_cors import CORS

pwd = os.path.dirname(os.path.realpath(__file__))
proj_path = os.path.dirname(pwd)
core_path = os.path.join(proj_path, "core")
sys.path.append(core_path)
os.chdir(core_path)
import deepstarchild as starchild

server = Flask(__name__)
CORS(server)  # 启用跨域支持
app = starchild.StarChild(starchild.TEMPLATES)

def b64_to_file(base64_string, outfile):
    imgdata = base64.b64decode(base64_string)
    pillow = Image.open(io.BytesIO(imgdata))
    # 转换为 RGB 模式（处理 RGBA 和 P 模式）
    if pillow.mode in ('RGBA', 'P', 'LA', 'L'):
        pillow = pillow.convert('RGB')
    pillow.save(outfile)
    return outfile

def img_data_to_b64(img):
    pil_img = Image.fromarray(img)
    # 转换为 RGB 模式（处理 RGBA 和 P 模式）
    if pil_img.mode in ('RGBA', 'P', 'LA', 'L'):
        pil_img = pil_img.convert('RGB')
    buff = io.BytesIO()
    pil_img.save(buff, format="JPEG")
    return base64.b64encode(buff.getvalue()).decode("utf-8")

@server.route("/index")
def index():
    return jsonify({
            "message":"StarChild shape recognizer is running",
            "interface":"/api/getPrediction",
            })

@server.route("/api/getPrediction", methods=["GET", "POST"])
def get_info():
    res = {
        'status': 0,
        'message': None,
        'data': None,
    }
    try:
        data = request.json
        # Parsing data
        gt = data['gt']
        base64_string = data['img_b64']
        # Saving image to temp location and get path
        img_path = b64_to_file(base64_string, "__temp.jpg")
        # Perform evaluation and save result
        res['message'], res_data_raw = app.evaluate_one_image(img_path, gt)
        res['data'] = img_data_to_b64(res_data_raw)
        return jsonify(res)
    except Exception as e:
        res['status'] = 2
        res['message'] = str(e)
        return jsonify(res)

if __name__ == '__main__':
    server.run(host="0.0.0.0", port=1337)