#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov  3 13:53:31 2026

@author: shahdsakkour
"""

import matplotlib.pyplot as plt
import numpy as np

control = np.loadtxt('/Users/shahdsakkour/Downloads/T-test - Sheet2.csv', delimiter=',', skiprows=1, usecols= range(1,13))
exp = np.loadtxt('/Users/shahdsakkour/Downloads/T-test - Sheet3.csv', delimiter=',', skiprows=1, usecols= range(1,13))

r = np.arange(10, 471, 10)

#%%
control_mean = np.mean(control, axis = 1)
exp_mean = np.mean(exp, axis = 1)
control_bars = np.std(control, axis = 1)/np.sqrt(12)
exp_bars = np.std(exp, axis = 1)/np.sqrt(12)


plt.figure(figsize=(12, 5))
plt.errorbar(r, control_mean, label = 'mCherry RNAi', marker = 'o', color = '#AA336A', yerr=control_bars, capsize = 4)
plt.errorbar(r, exp_mean, label = 'Milt RNAi', marker = 's', color = '#008080', yerr = exp_bars, capsize = 4)
plt.xticks(np.arange(0, 471, 50))
plt.xlabel(r'Distance From Cell Soma $(\mu$m)', fontsize = 16)
plt.ylabel('# Of Branch Intersections', fontsize = 16)
plt.plot([150, 150, 310, 310], [23, 24, 24, 23], color = 'black')
plt.text(220, 24.2, '****', size = 16, weight = 'bold')
plt.plot([130, 130, 140, 140], [23, 24, 24, 23], color = 'black')
plt.text(126, 24.2, '***', size = 16, weight = 'bold')
plt.plot([320, 320, 380, 380], [23, 24, 24, 23], color = 'black')
plt.text(340, 24.2, '***', size = 16, weight = 'bold')
plt.legend(fontsize = 16)
plt.ylim(0, 26)
plt.savefig('sholl_figure', dpi = 300, bbox_inches="tight")
plt.show()

#%%

control_SNT = np.loadtxt('/Users/shahdsakkour/Downloads/SNT data - Sheet2.csv', delimiter=',')
control_tips = control_SNT[:, 0]
control_path = control_SNT[:, 1]

exp_SNT = np.loadtxt('/Users/shahdsakkour/Downloads/SNT data - Sheet3.csv', delimiter=',')
exp_tips = exp_SNT[:, 0]
exp_path = exp_SNT[:, 1]


control_tips_mean = np.mean(control_tips)
control_path_mean = np.mean(control_path)
exp_tips_mean = np.mean(exp_tips)
exp_path_mean = np.mean(exp_path)

tips_bar = [np.std(control_tips)/12, np.std(exp_tips)/12]

x_control = [4.3] * 12
x_exp = [5.7] * 12

plt.figure(figsize=(5,7))
plt.bar([4.3, 5.7], [control_tips_mean, exp_tips_mean], width = 0.8, yerr = tips_bar, capsize = 6, color = ['#AA336A', '#008080'])
plt.scatter(x_control, control_tips, color = '#E37383', s = 50)
plt.xlim(left = 3, right = 7)
plt.scatter(x_exp, exp_tips, color = '#13D4D4', s = 50) 
plt.xticks ([4.3, 5.7], ['mCherry RNAi', 'Milt RNAi'], size = 12)
plt.ylabel('# of Tips', size = 15)
plt.yticks(np.arange(0, 101, 10))
plt.plot([4.3, 4.3, 5.7, 5.7], [80, 84, 84, 80], color = 'black')
plt.text(4.84, 86, '***', size = 16, weight = 'bold')
plt.savefig('SNT_tips', dpi = 300, bbox_inches = 'tight')
plt.show()


path_bar = [np.std(control_path)/12, np.std(exp_path)/12]


plt.figure(figsize=(5,7))
plt.bar([4.3, 5.7], [control_path_mean, exp_path_mean], width = 0.8, yerr = path_bar, capsize = 6, color = ['#AA336A', '#008080'])
plt.scatter(x_control, control_path, color = '#E37383', s = 50)
plt.xlim(left = 3, right = 7)
plt.scatter(x_exp, exp_path, color = '#13D4D4', s = 50) 
plt.xticks ([4.3, 5.7], ['mCherry RNAi', 'Milt RNAi'], size = 12)
plt.yticks(np.arange(0, 10001, 1000))
plt.ylabel('Total Branch Length $(\mu$m)', size = 15)
plt.plot([4.3, 4.3, 5.7, 5.7], [8700, 9000, 9000, 8700], color = 'black')
plt.text(4.76, 9200, '****', size = 16, weight = 'bold')
plt.savefig('SNT_paths', dpi = 300, bbox_inches = 'tight')
plt.show()