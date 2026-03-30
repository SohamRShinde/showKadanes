import matplotlib.pyplot as plt
import numpy as np

def showKadanes(a_input):
    a = np.array(a_input)
    for i in range(1, len(a)):
        a[i] += a[i-1]
    
    snapshots = [] 
    line_heights = [0]
    
    current_state = a.copy()
    j = 0
    while True:
        snapshots.append(current_state)

        while j < len(current_state) and current_state[j] >= 0:
            j += 1
            
        if j >= len(current_state):
            break
            
        # Perform the shift up logic for the next snapshot
        current_state = np.concatenate((current_state[:j+1], current_state[j+1:] - current_state[j]))
        line_heights.append(line_heights[-1] - current_state[j])
        j += 1
    
    num_rows = len(snapshots)
    fig, axes = plt.subplots(num_rows, 1, figsize=(10, num_rows * 3), 
                             num="showKadanes",
                             squeeze=False, layout="constrained")
    axes = axes.flatten()

    for i, state in enumerate(snapshots):
        ax = axes[i]
        colors = ['firebrick' if val < 0 else 'seagreen' for val in state]
        bars = ax.bar(range(len(state)), state, color=colors, edgecolor='black')
        
        # This gives the Shifted X-Axis look
        for step_idx in range(i + 1):
            # The first baseline is bold/black, all that follow are faded/dashed
            is_first = (step_idx == 0)
            alpha = 1 if is_first else 1
            style = '-' if is_first else '--'
            width = 1.5 if is_first else 1.0
            ax.axhline(line_heights[step_idx], color='black', 
                       linewidth=width, linestyle=style, alpha=alpha)
        
        # Styling
        ax.set_yticks([])
        ax.set_xticks([])
        ax.set_title(f"Sum {i+1}", loc='left', fontsize=12, fontweight='bold')
        ax.bar_label(bars, padding=2)
        
        #Remove the box frames
        for s in ['top', 'right', 'left', 'bottom']:
            ax.spines[s].set_visible(False)

    plt.show()

showKadanes([-2,1,-3,4,-1,2,1,-5,4])