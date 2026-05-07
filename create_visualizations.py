"""
MALICIOUS LOGIN DETECTOR - VISUALIZATION SUITE
Creates professional charts and graphs from exported C program data
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import networkx as nx
from matplotlib.patches import Patch
import numpy as np

# Set style for professional-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

def create_user_risk_chart():
    """Bar chart: Top risky users with color-coded categories"""
    try:
        df = pd.read_csv('export_user_stats.csv')
        
        # Get top 20 users
        top_users = df.head(20)
        
        # Create color mapping
        color_map = {'Red': '#e74c3c', 'Orange': '#f39c12', 'Green': '#27ae60'}
        colors = [color_map[c] for c in top_users['Color']]
        
        plt.figure(figsize=(14, 8))
        bars = plt.bar(range(len(top_users)), top_users['FailedAttempts'], color=colors)
        
        plt.xlabel('Users', fontsize=12, fontweight='bold')
        plt.ylabel('Failed Login Attempts', fontsize=12, fontweight='bold')
        plt.title('Top 20 High-Risk Users by Failed Login Attempts', 
                  fontsize=14, fontweight='bold', pad=20)
        plt.xticks(range(len(top_users)), top_users['Username'], rotation=45, ha='right')
        
        # Add legend
        legend_elements = [
            Patch(facecolor='#e74c3c', label='Attack (>4 failures)'),
            Patch(facecolor='#f39c12', label='Suspicious (3-4 failures)'),
            Patch(facecolor='#27ae60', label='Normal (≤2 failures)')
        ]
        plt.legend(handles=legend_elements, loc='upper right')
        
        # Add value labels on bars
        for i, bar in enumerate(bars):
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}',
                    ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        plt.savefig('viz_user_risk_chart.png', dpi=300, bbox_inches='tight')
        print("✓ Created: viz_user_risk_chart.png")
        plt.close()
        
    except FileNotFoundError:
        print("✗ Error: export_user_stats.csv not found. Run export from C program first.")

def create_category_pie_chart():
    """Pie chart: Distribution of user categories"""
    try:
        df = pd.read_csv('export_user_stats.csv')
        
        category_counts = df['Category'].value_counts()
        
        colors = ['#27ae60', '#f39c12', '#e74c3c']
        explode = (0.05, 0.05, 0.1)  # Explode Attack slice
        
        plt.figure(figsize=(10, 8))
        plt.pie(category_counts.values, labels=category_counts.index, 
                autopct='%1.1f%%', colors=colors, explode=explode,
                startangle=90, textprops={'fontsize': 12, 'fontweight': 'bold'})
        
        plt.title('User Classification Distribution', 
                  fontsize=14, fontweight='bold', pad=20)
        
        plt.tight_layout()
        plt.savefig('viz_category_distribution.png', dpi=300, bbox_inches='tight')
        print("✓ Created: viz_category_distribution.png")
        plt.close()
        
    except FileNotFoundError:
        print("✗ Error: export_user_stats.csv not found.")

def create_sorting_performance_chart():
    """Bar chart: Sorting algorithm performance comparison"""
    try:
        df = pd.read_csv('export_sorting_performance.csv')
        
        plt.figure(figsize=(12, 8))
        
        colors = ['#3498db', '#9b59b6', '#27ae60', '#e67e22']
        bars = plt.bar(df['Algorithm'], df['TimeSeconds'], color=colors)
        
        plt.xlabel('Sorting Algorithm', fontsize=12, fontweight='bold')
        plt.ylabel('Execution Time (seconds)', fontsize=12, fontweight='bold')
        plt.title('Sorting Algorithm Performance Comparison', 
                  fontsize=14, fontweight='bold', pad=20)
        plt.xticks(rotation=15, ha='right')
        
        # Add complexity labels
        for i, (algo, time, complexity) in enumerate(zip(df['Algorithm'], 
                                                          df['TimeSeconds'], 
                                                          df['Complexity'])):
            plt.text(i, time, f'{time:.6f}s\n{complexity}',
                    ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        plt.yscale('log')  # Logarithmic scale to show differences
        plt.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('viz_sorting_performance.png', dpi=300, bbox_inches='tight')
        print("✓ Created: viz_sorting_performance.png")
        plt.close()
        
    except FileNotFoundError:
        print("✗ Error: export_sorting_performance.csv not found.")

def create_network_graph():
    """Network graph: Attack patterns (IP → User connections)"""
    try:
        nodes_df = pd.read_csv('export_graph_nodes.csv')
        edges_df = pd.read_csv('export_graph_edges.csv')
        
        G = nx.DiGraph()
        
        # Add nodes with attributes
        for _, node in nodes_df.iterrows():
            G.add_node(node['Id'], label=node['Label'], 
                      node_type=node['Type'], color=node['Color'])
        
        # Add edges
        for _, edge in edges_df.iterrows():
            G.add_edge(edge['Source'], edge['Target'], weight=edge['Weight'])
        
        plt.figure(figsize=(16, 12))
        
        # Position nodes using spring layout
        pos = nx.spring_layout(G, k=2, iterations=50)
        
        # Separate node types
        ip_nodes = [n for n, attr in G.nodes(data=True) if attr['node_type'] == 'IP']
        hacker_nodes = [n for n, attr in G.nodes(data=True) if attr['node_type'] == 'Hacker']
        bot_nodes = [n for n, attr in G.nodes(data=True) if attr['node_type'] == 'Bot']
        suspicious_nodes = [n for n, attr in G.nodes(data=True) if attr['node_type'] == 'Suspicious']
        user_nodes = [n for n, attr in G.nodes(data=True) if attr['node_type'] == 'User']
        
        # Draw different node types with different styles
        nx.draw_networkx_nodes(G, pos, nodelist=ip_nodes, 
                              node_color='#3498db', node_size=300, label='IP Address')
        nx.draw_networkx_nodes(G, pos, nodelist=hacker_nodes, 
                              node_color='#e74c3c', node_size=500, label='Hacker', 
                              node_shape='s')
        nx.draw_networkx_nodes(G, pos, nodelist=bot_nodes, 
                              node_color='#9b59b6', node_size=400, label='Bot', 
                              node_shape='^')
        nx.draw_networkx_nodes(G, pos, nodelist=suspicious_nodes, 
                              node_color='#f39c12', node_size=300, label='Suspicious')
        nx.draw_networkx_nodes(G, pos, nodelist=user_nodes, 
                              node_color='#27ae60', node_size=200, label='Normal User')
        
        # Draw edges with varying thickness based on weight
        edges = G.edges()
        weights = [G[u][v]['weight'] for u, v in edges]
        max_weight = max(weights) if weights else 1
        
        nx.draw_networkx_edges(G, pos, alpha=0.3, 
                              width=[w/max_weight * 3 for w in weights],
                              edge_color='gray', arrows=True, 
                              arrowsize=10, arrowstyle='->')
        
        # Draw labels (only for top nodes to avoid clutter)
        important_nodes = list(hacker_nodes) + list(bot_nodes)[:5]
        labels = {n: n for n in important_nodes}
        nx.draw_networkx_labels(G, pos, labels, font_size=8)
        
        plt.title('Attack Network: IP Addresses → Target Users', 
                  fontsize=14, fontweight='bold', pad=20)
        plt.legend(scatterpoints=1, loc='upper left', fontsize=10)
        plt.axis('off')
        plt.tight_layout()
        
        plt.savefig('viz_network_graph.png', dpi=300, bbox_inches='tight')
        print("✓ Created: viz_network_graph.png")
        plt.close()
        
    except FileNotFoundError:
        print("✗ Error: export_graph_nodes.csv or export_graph_edges.csv not found.")
    except Exception as e:
        print(f"✗ Error creating network graph: {e}")

def create_tree_classification_chart():
    """Stacked bar chart: Tree classification summary"""
    try:
        df = pd.read_csv('export_tree_classification.csv')
        
        category_counts = df['Category'].value_counts()
        
        plt.figure(figsize=(10, 8))
        
        colors = {'Normal': '#27ae60', 'Suspicious': '#f39c12', 'Attack': '#e74c3c'}
        
        bars = []
        labels = []
        bar_colors = []
        
        for category in ['Normal', 'Suspicious', 'Attack']:
            if category in category_counts.index:
                bars.append(category_counts[category])
                labels.append(f'{category}\n({category_counts[category]} users)')
                bar_colors.append(colors[category])
        
        plt.bar(range(len(bars)), bars, color=bar_colors, edgecolor='black', linewidth=2)
        plt.xticks(range(len(bars)), labels, fontsize=11, fontweight='bold')
        plt.ylabel('Number of Users', fontsize=12, fontweight='bold')
        plt.title('Attack Classification Tree Results', 
                  fontsize=14, fontweight='bold', pad=20)
        
        # Add value labels
        for i, v in enumerate(bars):
            plt.text(i, v + max(bars)*0.02, str(v), 
                    ha='center', va='bottom', fontsize=12, fontweight='bold')
        
        plt.grid(axis='y', alpha=0.3)
        plt.tight_layout()
        
        plt.savefig('viz_tree_classification.png', dpi=300, bbox_inches='tight')
        print("✓ Created: viz_tree_classification.png")
        plt.close()
        
    except FileNotFoundError:
        print("✗ Error: export_tree_classification.csv not found.")

def create_all_visualizations():
    """Generate all visualizations"""
    print("\n" + "="*50)
    print("  GENERATING VISUALIZATIONS")
    print("="*50 + "\n")
    
    create_user_risk_chart()
    create_category_pie_chart()
    create_sorting_performance_chart()
    create_tree_classification_chart()
    create_network_graph()
    
    print("\n" + "="*50)
    print("  VISUALIZATION COMPLETE!")
    print("="*50)
    print("\nGenerated files:")
    print("  1. viz_user_risk_chart.png")
    print("  2. viz_category_distribution.png")
    print("  3. viz_sorting_performance.png")
    print("  4. viz_tree_classification.png")
    print("  5. viz_network_graph.png")
    print("\nUse these images in your presentation/report!")
    print("="*50 + "\n")

if __name__ == "__main__":
    create_all_visualizations()