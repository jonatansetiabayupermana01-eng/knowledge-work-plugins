# Simulated monthly orders

Read when starting a simple static bar chart.

```python
import matplotlib.pyplot as plt

with plt.style.context('default'):
    fig, ax = plt.subplots(figsize=(10, 6), layout='constrained')
    ax.bar(['April', 'May'], [40, 48], color='#126789')
    ax.set(xlabel='Month', ylabel='Orders')
    ax.set_title('Simulated orders rose 20% from April to May', fontsize=14, weight='bold')
    ax.spines[['top', 'right']].set_visible(False)
    fig.savefig('chart_name.png', dpi=150)
```
