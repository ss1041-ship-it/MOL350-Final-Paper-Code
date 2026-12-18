#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 12 14:47:18 2026

@author: shahdsakkour
"""

import matplotlib.pyplot as plt
import numpy as np
import os

os.chdir('/Users/shahdsakkour/Desktop/MOL350/')

taper_percentage = [0, 100]

plt.figure(figsize=(6,7))
plt.bar([1, 2.5], [100, 100], width = 0.8, capsize = 6, color = ['#AA336A', '#008080'], label = ['no lumen tapering', 'lumen tapering'])
plt.xticks ([1, 2.5], ['mCherry RNAi', 'Milt RNAi'], size = 12)
plt.ylabel('percentage', size = 15)
plt.xlim(left = 0, right = 6)
plt.yticks(np.arange(0, 101, 50))
plt.plot([1.15, 1.15, 2.35, 2.35], [104, 107, 107, 104], color = 'black')
plt.text(1.5, 108, '****', size = 16, weight = 'bold')
plt.legend(fontsize = 11)
plt.savefig('tapering', dpi = 300, bbox_inches = 'tight')
plt.show()

normal_lumen_numbers_percentage = [0, 100]

plt.figure(figsize=(8,7))
plt.bar([1, 2.5], [100, 100], width = 0.8, capsize = 6, color = ['#AA336A', '#008080'], label = ['1 or 2 lumens per branch', '>2 lumens or no lumen per branch'])
plt.xticks ([1, 2.5], ['mCherry RNAi', 'Milt RNAi'], size = 12)
plt.ylabel('percentage', size = 15)
plt.xlim(left = 0, right = 6)
plt.plot([1.15, 1.15, 2.35, 2.35], [104, 107, 107, 104], color = 'black')
plt.text(1.5, 108, '****', size = 16, weight = 'bold')
plt.yticks(np.arange(0, 101, 50))
plt.legend(fontsize = 11)
plt.savefig('lumen numbers', dpi = 300, bbox_inches = 'tight')
plt.show()

Truncated_percentage = [0, 50]

plt.figure(figsize=(6,7))
plt.bar([1], [100], width = 0.8, color = ['#AA336A'], label = ['Not Truncated'])
plt.bar([2.5], [100, 100], width = 0.8, color = ['#AA336A'])
plt.bar([2.5], [50], width = 0.8, color = ['#008080'], label = ['Truncated'])
plt.xticks ([1, 2.5], ['mCherry RNAi', 'Milt RNAi'], size = 12)
plt.ylabel('percentage', size = 15)
plt.xlim(left = 0, right = 6)
plt.yticks(np.arange(0, 101, 50))
plt.plot([1.15, 1.15, 2.35, 2.35], [104, 107, 107, 104], color = 'black')
plt.text(1.7, 108, '*', size = 16, weight = 'bold')
plt.legend(fontsize = 11)
plt.savefig('truncated', dpi = 300, bbox_inches = 'tight')
plt.show()

