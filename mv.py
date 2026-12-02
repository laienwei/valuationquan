#!/usr/bin/env python
# coding: utf-8
from pathlib import Path
import shutil,os,sys
dsp=r'//mnt/y'
des=r'//mnt/d/valuationquan-tencent/lai/valuationquan'
curdir=Path(des)
result_list=[]
for item in curdir.iterdir():
     if item.is_dir():
         for file in item.rglob('*.xlsx'):
             rel_path=file.relative_to(curdir)
             result_list.append(str(rel_path))
print(result_list)

result_list1=[]
result_list0=['szseinnovation100index/szseinnovation100indexmodel1.xlsx','szseinnovation100index/szseinnovation100indexmodel1cn.xlsx','szseinnovation100index/szseinnovation100indexmodel1prac.xlsx','CNIESG300index/CNIESG300indexmodel1.xlsx','CNIESG300index/CNIESG300indexmodel1cn.xlsx']
a=list(Path(des).glob('*.xlsx'))
for i in a:
     rel_path=i.relative_to(curdir)
     result_list1.append(str(rel_path))
result_list11=result_list0+result_list1
if (sys.argv[1:]):
    try:
         for i in result_list:
             source_path=dsp + '//' + i
             shutil.copy2(source_path, des + '//' +  i)
    except Exception as e:
         print(f"复制232机源文件失败: {e}")
else:
    try:
         for i in result_list11:
             source_path=dsp + '//' + i
             shutil.copy2(source_path, des + '//' +  i)
    except Exception as e:
         print(f"复制232机源文件失败: {e}")