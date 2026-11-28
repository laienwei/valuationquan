#!/usr/bin/env python
# coding: utf-8
from pathlib import Path
import shutil,os
dsp=r'//mnt/y'
des=r'//mnt/d/valuationquan-tencent/lai/valuationquan'
curdir=Path('/mnt/d/valuationquan/')
result_list=[]
for item in curdir.iterdir():
     if item.is_dir():
         for file in item.rglob('*.xlsx'):
             rel_path=file.relative_to(curdir)
             result_list.append(str(rel_path))
print(result_list)
try:
     for i in result_list:
         source_path=dsp + '//' + i
         shutil.copy2(source_path, des + '//' +  i)
except Exception as e:
     print(f"复制232机源文件失败: {e}")