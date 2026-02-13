import matplotlib.pyplot as plt
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def show_graphs(indices, bust_data, new_vals, changed_vals, window_size='1600x900'):
    # Create the graphs
    fig, (ax_bust, ax_new, ax_changed) = plt.subplots(nrows=3, ncols=1, figsize=(12, 14))

    ax_bust.plot(indices, bust_data, marker='o', linestyle='-', linewidth=1, markersize=2, color='green')
    ax_bust.set_xlabel('Index')
    ax_bust.set_ylabel('Bust Value')
    ax_bust.set_title('Bust Data Visualization - Left Click & Drag to Pan, Right Click & Drag to Zoom')
    ax_bust.grid(True, alpha=0.3)

    # Uncomment if you want to show new_vals
    # ax_new.plot(indices, new_vals, marker='o', linestyle='-', linewidth=1, markersize=2, color='blue')
    # ax_new.set_xlabel('Index')
    # ax_new.set_ylabel('New Data')
    # ax_new.set_title('New Data Visualization')
    # ax_new.grid(True, alpha=0.3)

    ax_changed.plot(indices, changed_vals, marker='o', linestyle='-', linewidth=1, markersize=1, color='purple')
    if len(changed_vals) > 1:
        x_start = indices.iloc[0]
        x_end = indices.iloc[-1]
        y_start = 1900
        y_end = 0
        print(f'Line from ({x_start}, {y_start}) to ({x_end}, {y_end})')
        ax_changed.plot([x_start, x_end], [y_start, y_end], linestyle='--', linewidth=2, color='red')
    ax_changed.set_xlabel('Index')
    ax_changed.set_ylabel('Changed Data')
    ax_changed.set_title('Changed Data Visualization')
    ax_changed.grid(True, alpha=0.3)

    # Variables to track mouse state
    pan_data = {'pressed': False, 'xpress': None, 'ypress': None, 'ax': None}

    def on_press(event):
        """Handle mouse press event"""
        if event.inaxes not in (ax_bust, ax_new, ax_changed):
            return
        if event.button == 1:  # Left click for panning
            pan_data['pressed'] = True
            pan_data['xpress'] = event.xdata
            pan_data['ypress'] = event.ydata
            pan_data['ax'] = event.inaxes

    def on_release(event):
        """Handle mouse release event"""
        pan_data['pressed'] = False
        pan_data['xpress'] = None
        pan_data['ypress'] = None
        pan_data['ax'] = None

    def on_motion(event):
        """Handle mouse motion for panning"""
        if not pan_data['pressed'] or event.inaxes != pan_data['ax']:
            return

        if event.button == 1:  # Left click drag for panning
            # guard against None (cursor may leave axes briefly)
            if event.xdata is None or event.ydata is None or pan_data['xpress'] is None or pan_data['ypress'] is None:
                return
            dx = event.xdata - pan_data['xpress']
            dy = event.ydata - pan_data['ypress']

            target_ax = pan_data['ax']
            cur_xlim = target_ax.get_xlim()
            cur_ylim = target_ax.get_ylim()

            width = cur_xlim[1] - cur_xlim[0]
            height = cur_ylim[1] - cur_ylim[0]

            new_xlim0 = cur_xlim[0] - dx
            new_xlim1 = cur_xlim[1] - dx

            # Clamp x-axis within data bounds to avoid offsetting to 0
            xmin = indices.min()
            xmax = indices.max()
            if new_xlim0 < xmin:
                new_xlim0 = xmin
                new_xlim1 = xmin + width
            if new_xlim1 > xmax:
                new_xlim1 = xmax
                new_xlim0 = xmax - width

            new_ylim0 = cur_ylim[0] - dy
            new_ylim1 = cur_ylim[1] - dy

            target_ax.set_xlim([new_xlim0, new_xlim1])
            target_ax.set_ylim([new_ylim0, new_ylim1])
            fig.canvas.draw_idle()

    def on_scroll(event):
        """Handle mouse scroll for zooming"""
        if event.inaxes not in (ax_bust, ax_new, ax_changed):
            return

        target_ax = event.inaxes
        cur_xlim = target_ax.get_xlim()
        cur_ylim = target_ax.get_ylim()

        xdata = event.xdata
        ydata = event.ydata

        if event.button == 'up':
            scale_factor = 0.8  # Zoom in
        elif event.button == 'down':
            scale_factor = 1.2  # Zoom out
        else:
            return

        new_width = (cur_xlim[1] - cur_xlim[0]) * scale_factor
        new_height = (cur_ylim[1] - cur_ylim[0]) * scale_factor

        relx = (cur_xlim[1] - xdata) / (cur_xlim[1] - cur_xlim[0])
        rely = (cur_ylim[1] - ydata) / (cur_ylim[1] - cur_ylim[0])

        target_ax.set_xlim([xdata - new_width * (1 - relx), xdata + new_width * relx])
        target_ax.set_ylim([ydata - new_height * (1 - rely), ydata + new_height * rely])
        fig.canvas.draw_idle()

    # Connect event handlers
    fig.canvas.mpl_connect('button_press_event', on_press)
    fig.canvas.mpl_connect('button_release_event', on_release)
    fig.canvas.mpl_connect('motion_notify_event', on_motion)
    fig.canvas.mpl_connect('scroll_event', on_scroll)

    plt.tight_layout()

    # Embed matplotlib figure in a scrollable Tk window
    root = tk.Tk()
    root.title('Data Visualizations')
    root.geometry(window_size)

    container = tk.Frame(root)
    container.pack(fill=tk.BOTH, expand=True)

    canvas = tk.Canvas(container)
    v_scroll = tk.Scrollbar(container, orient=tk.VERTICAL, command=canvas.yview)
    canvas.configure(yscrollcommand=v_scroll.set)

    v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    inner_frame = tk.Frame(canvas)
    canvas.create_window((0, 0), window=inner_frame, anchor='nw')

    fig_canvas = FigureCanvasTkAgg(fig, master=inner_frame)
    fig_canvas.draw()
    fig_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def _update_scrollregion(event=None):
        canvas.configure(scrollregion=canvas.bbox('all'))

    inner_frame.bind('<Configure>', _update_scrollregion)

    def _on_close():
        root.quit()
        root.destroy()
        plt.close(fig)

    root.protocol('WM_DELETE_WINDOW', _on_close)

    root.mainloop()
