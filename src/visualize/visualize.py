import plotly.graph_objects as go

def visualize_skiplist(skiplist, operation=None, operation_key=None, search_path=None):
    # Build node positions
    node_pos = {}
    cur = skiplist.head.forward[0]
    x = 0
    while cur:
        node_pos[cur.key] = x
        x += 1
        cur = cur.forward[0]
    
    if not node_pos:
        return None
    
    fig = go.Figure()
    
    # Draw lines between nodes at each level
    for lvl in range(skiplist.level + 1):
        cur = skiplist.head
        while cur.forward[lvl]:
            next_node = cur.forward[lvl]
            if cur.key == -float("inf"):
                x0 = -1
            else:
                x0 = node_pos[cur.key]
            x1 = node_pos[next_node.key]
            
            fig.add_trace(go.Scatter(
                x=[x0, x1],
                y=[lvl, lvl],
                mode='lines',
                line=dict(color='lightblue', width=2),
                showlegend=False,
                hoverinfo='skip'
            ))
            cur = next_node
    
    # Draw search path with red lines if search operation
    if search_path and len(search_path) > 0:
        for i in range(len(search_path) - 1):
            key1, lvl1 = search_path[i]
            key2, lvl2 = search_path[i + 1]
            
            if key1 in node_pos and key2 in node_pos:
                x1 = node_pos[key1]
                x2 = node_pos[key2]
                
                # If same key but different level (moving down)
                if key1 == key2 and lvl1 != lvl2:
                    fig.add_trace(go.Scatter(
                        x=[x1, x2],
                        y=[lvl1, lvl2],
                        mode='lines',
                        line=dict(color='red', width=4, dash='dot'),
                        showlegend=False,
                        hoverinfo='skip'
                    ))
                # If different keys (moving forward horizontally)
                elif key1 != key2 and lvl1 == lvl2:
                    fig.add_trace(go.Scatter(
                        x=[x1, x2],
                        y=[lvl1, lvl2],
                        mode='lines',
                        line=dict(color='red', width=4),
                        showlegend=False,
                        hoverinfo='skip'
                    ))
    
    # Draw boxes for nodes
    # Extract unique (key, level) pairs from search path
    path_positions = set()
    if search_path:
        path_positions = set(search_path)
    
    for key, x_pos in node_pos.items():
        # Find which levels this node appears on
        levels = []
        for lvl in range(skiplist.level + 1):
            cur = skiplist.head.forward[lvl]
            while cur:
                if cur.key == key:
                    levels.append(lvl)
                    break
                cur = cur.forward[lvl]
        
        # Draw box for each level this node appears on
        for lvl in levels:
            # Determine node color based on operation and if it's in search path at this level
            node_color = 'lightgreen'
            border_color = 'darkgreen'
            
            # Check if this specific (key, level) is in search path
            if (key, lvl) in path_positions:
                node_color = 'lightcoral'
                border_color = 'red'
            
            # Target node for search is darker red
            if (operation == 'search' or operation == 'search_fail') and key == operation_key and lvl == 0:
                node_color = 'red'
                border_color = 'darkred'
            
            # Other operations
            if operation == 'insert' and key == operation_key:
                node_color = 'lightblue'
                border_color = 'blue'
            elif operation == 'delete' and key == operation_key:
                node_color = 'lightgray'
                border_color = 'gray'
            fig.add_trace(go.Scatter(
                x=[x_pos],
                y=[lvl],
                mode='markers+text',
                marker=dict(
                    size=40,
                    color=node_color,
                    symbol='square',
                    line=dict(color=border_color, width=2)
                ),
                text=str(key),
                textposition='middle center',
                textfont=dict(size=12, color='black', family='Arial Black'),
                showlegend=False,
                hovertemplate=f'Key: {key}<br>Level: {lvl}<extra></extra>'
            ))
    
    # Update layout
    title_text = 'Skip List Visualization'
    if operation == 'insert' and operation_key is not None:
        title_text = f'Skip List - Insert Path for: {operation_key}'
    elif operation == 'search' and operation_key is not None:
        title_text = f'Skip List - Search Path for: {operation_key}'
    elif operation == 'delete' and operation_key is not None:
        title_text = f'Skip List - Delete Path for: {operation_key}'
    elif operation == 'search_fail' and operation_key is not None:
        title_text = f'Skip List - Search Failed for: {operation_key}'
    elif operation == 'range_query':
        title_text = f'Skip List - Range Query Search Path'
    
    fig.update_layout(
        title=dict(
            text=title_text,
            font=dict(size=18, color='white'),
        ),
        xaxis=dict(
            title='Node Position',
            showgrid=True,
            gridcolor='lightgray',
            zeroline=False,
            range=[-1.5, len(node_pos) + 0.5]
        ),
        yaxis=dict(
            title='Level',
            showgrid=True,
            gridcolor='lightgray',
            zeroline=False,
            tickmode='linear',
            tick0=0,
            dtick=1,
            range=[-0.5, skiplist.level + 0.5]
        ),
        height=max(400, (skiplist.level + 1) * 80),
        plot_bgcolor='white',
        hovermode='x unified'
    )
    
    return fig
