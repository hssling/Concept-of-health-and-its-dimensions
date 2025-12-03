#!/usr/bin/env python3
"""
PNG Visualizations Generator for Health Dimensions PPTX
Creates high-quality PNG visualizations for PowerPoint presentations
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, ConnectionPatch
import numpy as np
import os
from pathlib import Path

# Set style for professional-looking plots
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 12
plt.rcParams['axes.labelsize'] = 14
plt.rcParams['axes.titlesize'] = 16
plt.rcParams['xtick.labelsize'] = 12
plt.rcParams['ytick.labelsize'] = 12

class HealthVisualizationsGenerator:
    def __init__(self, output_dir="visualizations"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

        # Define color scheme matching the PPTX theme
        self.colors = {
            'physical': '#FF6B6B',
            'mental': '#FFD33D',
            'emotional': '#FF8E53',
            'social': '#4ECDC4',
            'spiritual': '#A8E6CF',
            'environmental': '#45B7D1',
            'occupational': '#F7DC6F',
            'intellectual': '#85C1E9',
            'primary': '#2C3E50',
            'secondary': '#34495E',
            'success': '#27AE60',
            'warning': '#F1C40F',
            'danger': '#E74C3C',
            'background': '#F8F9FA',
            'text': '#2C3E50'
        }

    def create_health_metrics_pyramid(self):
        """Create Health Metrics Pyramid visualization"""
        fig, ax = plt.subplots(1, 1, figsize=(12, 8))
        fig.patch.set_facecolor('white')

        # Define pyramid levels
        levels = [
            {'name': 'Positive Health Outcomes', 'y': 0.8, 'height': 0.15, 'color': self.colors['success'],
             'metrics': ['Well-being', 'Quality of Life', 'Flourishing', 'Life Satisfaction']},
            {'name': 'Morbidity Measures', 'y': 0.5, 'height': 0.25, 'color': self.colors['warning'],
             'metrics': ['Disease Incidence', 'Prevalence Rates', 'DALYs', 'Disability Burden']},
            {'name': 'Basic Health Indicators', 'y': 0.15, 'height': 0.35, 'color': self.colors['primary'],
             'metrics': ['Mortality Rates', 'Life Expectancy', 'Infant Mortality', 'Birth Rates']}
        ]

        # Draw pyramid levels
        for level in levels:
            # Calculate trapezoid coordinates
            bottom_width = level['height'] * 2
            top_width = bottom_width * 0.7
            left = 0.5 - bottom_width/2
            right = 0.5 + bottom_width/2
            top_left = 0.5 - top_width/2
            top_right = 0.5 + top_width/2

            # Create trapezoid
            verts = [
                (left, level['y']),  # bottom left
                (right, level['y']),  # bottom right
                (top_right, level['y'] + level['height']),  # top right
                (top_left, level['y'] + level['height'])  # top left
            ]

            trapezoid = plt.Polygon(verts, facecolor=level['color'], alpha=0.8,
                                  edgecolor=self.colors['text'], linewidth=2)
            ax.add_patch(trapezoid)

            # Add level name
            ax.text(0.5, level['y'] + level['height']/2, level['name'],
                   ha='center', va='center', fontsize=14, fontweight='bold',
                   color='white')

            # Add metrics as bullet points
            y_offset = level['y'] + level['height'] - 0.03
            for metric in level['metrics']:
                ax.text(0.05, y_offset, f"• {metric}", ha='left', va='center',
                       fontsize=10, color=self.colors['text'])
                y_offset -= 0.02

        # Add connecting arrows
        for i in range(len(levels)-1):
            current = levels[i]
            next_level = levels[i+1]
            con = ConnectionPatch((0.5, current['y']), (0.5, next_level['y'] + next_level['height']),
                                "data", "data", arrowstyle="->", shrinkA=5, shrinkB=5,
                                mutation_scale=20, fc=self.colors['text'], color=self.colors['text'])
            ax.add_artist(con)

        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')

        # Add title
        plt.title('Health Metrics Pyramid\nComprehensive Health Assessment Framework',
                 fontsize=18, fontweight='bold', color=self.colors['primary'], pad=20)

        # Save the plot
        plt.tight_layout()
        output_path = self.output_dir / "health_metrics_pyramid.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()

        print(f"Created: {output_path}")
        return output_path

    def create_parks_five_pillars(self):
        """Create Park's Five Pillars visualization"""
        fig, ax = plt.subplots(1, 1, figsize=(14, 10))
        fig.patch.set_facecolor('white')

        # Define pillars
        pillars = [
            {'name': 'Hereditary\nFactors', 'x': 0.2, 'color': self.colors['physical'],
             'description': 'Genetic predisposition\nChromosomal abnormalities\nFamilial patterns'},
            {'name': 'Environmental\nFactors', 'x': 0.35, 'color': self.colors['environmental'],
             'description': 'Physical environment\nChemical exposure\nBiological agents\nSocial conditions'},
            {'name': 'Nutritional\nFactors', 'x': 0.5, 'color': self.colors['warning'],
             'description': 'Macronutrient balance\nMicronutrient status\nDietary patterns\nFood security'},
            {'name': 'Lifestyle\nFactors', 'x': 0.65, 'color': self.colors['mental'],
             'description': 'Tobacco use\nAlcohol consumption\nPhysical activity\nSleep patterns'},
            {'name': 'Health\nServices', 'x': 0.8, 'color': self.colors['success'],
             'description': 'Primary healthcare\nPreventive services\nHealthcare access\nQuality of care'}
        ]

        # Draw foundation base
        base = plt.Rectangle((0.1, 0.1), 0.8, 0.1, facecolor=self.colors['secondary'],
                           alpha=0.3, edgecolor=self.colors['text'], linewidth=2)
        ax.add_patch(base)
        ax.text(0.5, 0.15, 'Foundation of Health', ha='center', va='center',
               fontsize=12, fontweight='bold', color=self.colors['text'])

        # Draw pillars
        for pillar in pillars:
            # Pillar base
            pillar_base = plt.Rectangle((pillar['x']-0.03, 0.2), 0.06, 0.6,
                                      facecolor=pillar['color'], alpha=0.8,
                                      edgecolor=self.colors['text'], linewidth=2)
            ax.add_patch(pillar_base)

            # Pillar cap
            pillar_cap = plt.Rectangle((pillar['x']-0.04, 0.78), 0.08, 0.04,
                                     facecolor=self.colors['primary'], alpha=0.9,
                                     edgecolor=self.colors['text'], linewidth=2)
            ax.add_patch(pillar_cap)

            # Pillar name
            ax.text(pillar['x'], 0.83, pillar['name'], ha='right', va='bottom',
                   fontsize=11, fontweight='bold', color=self.colors['text'],
                   rotation=45)

            # Description
            desc_lines = pillar['description'].split('\n')
            y_pos = 0.7
            for line in desc_lines:
                ax.text(pillar['x'], y_pos, line, ha='center', va='center',
                       fontsize=8, color=self.colors['text'])
                y_pos -= 0.03

        # Add connecting arches to show interdependence
        for i in range(len(pillars)-1):
            start_x, start_y = pillars[i]['x'], 0.75
            end_x, end_y = pillars[i+1]['x'], 0.75

            # Create curved connection
            verts = []
            for t in np.linspace(0, 1, 20):
                x = start_x + (end_x - start_x) * t
                y = start_y + 0.1 * np.sin(np.pi * t)  # Sine curve for arch
                verts.append((x, y))

            arch = plt.Polygon(verts, facecolor='none', edgecolor=self.colors['text'],
                             linewidth=1, alpha=0.5)
            ax.add_patch(arch)

        # Add central integration circle
        integration_circle = plt.Circle((0.5, 0.85), 0.08, facecolor=self.colors['success'],
                                      alpha=0.8, edgecolor=self.colors['text'], linewidth=2)
        ax.add_patch(integration_circle)
        ax.text(0.5, 0.85, 'Health\nState', ha='center', va='center',
               fontsize=10, fontweight='bold', color='white')

        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')

        # Add title
        plt.title("Park's Five Pillars of Health Determinants\n(Chapter 2, Park's Textbook)",
                 fontsize=18, fontweight='bold', color=self.colors['primary'], pad=20)

        # Save the plot
        plt.tight_layout()
        output_path = self.output_dir / "parks_five_pillars.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()

        print(f"Created: {output_path}")
        return output_path

    def create_flourishing_health_spectrum(self):
        """Create Flourishing Health Spectrum visualization"""
        fig, ax = plt.subplots(1, 1, figsize=(14, 8))
        fig.patch.set_facecolor('white')

        # Define spectrum levels
        spectrum_levels = [
            {'name': 'Languishing', 'range': '< 40', 'x_start': 0.05, 'x_end': 0.25,
             'color': self.colors['danger'], 'alpha': 0.8,
             'description': 'Poor mental health\nLow well-being\nLimited functioning'},
            {'name': 'Moderate', 'range': '40-47', 'x_start': 0.25, 'x_end': 0.55,
             'color': self.colors['warning'], 'alpha': 0.8,
             'description': 'Average functioning\nRoom for improvement\nMixed well-being'},
            {'name': 'Flourishing', 'range': '≥ 48', 'x_start': 0.55, 'x_end': 0.95,
             'color': self.colors['success'], 'alpha': 0.8,
             'description': 'Optimal functioning\nHigh well-being\nPsychological prosperity'}
        ]

        # Draw spectrum gradient background
        gradient = np.linspace(0, 1, 100).reshape(1, -1)
        gradient = np.vstack((gradient, gradient))

        # Create spectrum bar
        for level in spectrum_levels:
            rect = plt.Rectangle((level['x_start'], 0.3), level['x_end']-level['x_start'], 0.4,
                               facecolor=level['color'], alpha=level['alpha'],
                               edgecolor=self.colors['text'], linewidth=2)
            ax.add_patch(rect)

            # Add level name and range
            ax.text((level['x_start'] + level['x_end'])/2, 0.75, level['name'],
                   ha='center', va='center', fontsize=14, fontweight='bold',
                   color=self.colors['text'])
            ax.text((level['x_start'] + level['x_end'])/2, 0.68, f"Score: {level['range']}",
                   ha='center', va='center', fontsize=12, color=self.colors['text'])

            # Add description
            desc_lines = level['description'].split('\n')
            y_pos = 0.55
            for line in desc_lines:
                ax.text((level['x_start'] + level['x_end'])/2, y_pos, line,
                       ha='center', va='center', fontsize=10, color=self.colors['text'])
                y_pos -= 0.05

        # Add scale indicators
        ax.text(0.05, 0.25, '0', ha='center', va='center', fontsize=12, fontweight='bold')
        ax.text(0.5, 0.25, '40', ha='center', va='center', fontsize=12, fontweight='bold')
        ax.text(0.95, 0.25, '56', ha='center', va='center', fontsize=12, fontweight='bold')

        # Add scale line
        ax.plot([0.05, 0.95], [0.2, 0.2], color=self.colors['text'], linewidth=3)
        ax.plot([0.05, 0.05], [0.18, 0.22], color=self.colors['text'], linewidth=2)
        ax.plot([0.5, 0.5], [0.18, 0.22], color=self.colors['text'], linewidth=2)
        ax.plot([0.95, 0.95], [0.18, 0.22], color=self.colors['text'], linewidth=2)

        # Add assessment examples
        examples = [
            {'score': 35, 'label': 'Clinical Depression', 'color': self.colors['danger']},
            {'score': 45, 'label': 'Average Adult', 'color': self.colors['warning']},
            {'score': 52, 'label': 'Optimal Functioning', 'color': self.colors['success']}
        ]

        for example in examples:
            x_pos = 0.05 + (example['score'] / 56) * 0.9
            ax.plot([x_pos, x_pos], [0.15, 0.25], color=example['color'], linewidth=2, alpha=0.7)
            ax.text(x_pos, 0.12, example['label'], ha='center', va='top',
                   fontsize=9, color=example['color'], fontweight='bold', rotation=45)

        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')

        # Add title
        plt.title('Flourishing Health Spectrum\nDiener et al. Flourishing Scale (8-item measure)',
                 fontsize=18, fontweight='bold', color=self.colors['primary'], pad=20)

        # Save the plot
        plt.tight_layout()
        output_path = self.output_dir / "flourishing_health_spectrum.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()

        print(f"Created: {output_path}")
        return output_path

    def create_21st_century_health_web(self):
        """Create 21st Century Health Web visualization"""
        fig, ax = plt.subplots(1, 1, figsize=(14, 14))
        fig.patch.set_facecolor('white')

        # Define web nodes (determinants)
        nodes = [
            {'name': 'Digital Health', 'x': 0.5, 'y': 0.85, 'color': self.colors['intellectual'],
             'connections': ['Social Media', 'AI & Tech', 'Telemedicine']},
            {'name': 'Climate Change', 'x': 0.15, 'y': 0.7, 'color': self.colors['environmental'],
             'connections': ['Air Quality', 'Heat Stress', 'Food Security']},
            {'name': 'Urbanization', 'x': 0.85, 'y': 0.7, 'color': self.colors['occupational'],
             'connections': ['Built Environment', 'Social Isolation', 'Traffic Pollution']},
            {'name': 'Globalization', 'x': 0.2, 'y': 0.3, 'color': self.colors['social'],
             'connections': ['Migration', 'Trade', 'Cultural Exchange']},
            {'name': 'Social Inequities', 'x': 0.8, 'y': 0.3, 'color': self.colors['danger'],
             'connections': ['Economic Disparity', 'Access Barriers', 'Policy Impact']},
            {'name': 'AI & Innovation', 'x': 0.5, 'y': 0.15, 'color': self.colors['mental'],
             'connections': ['Medical Tech', 'Data Analytics', 'Personalized Care']}
        ]

        # Central health state node
        central_node = {'name': 'Individual\nHealth State', 'x': 0.5, 'y': 0.5,
                       'color': self.colors['success']}

        # Draw connections between all nodes
        for i, node1 in enumerate(nodes):
            # Connect to central node
            con = ConnectionPatch((node1['x'], node1['y']), (central_node['x'], central_node['y']),
                                "data", "data", arrowstyle="->", shrinkA=15, shrinkB=15,
                                mutation_scale=15, fc=node1['color'], alpha=0.6, linewidth=2)
            ax.add_artist(con)

            # Connect to other nodes (selective connections for clarity)
            for j, node2 in enumerate(nodes[i+1:], i+1):
                if abs(node1['x'] - node2['x']) < 0.4 and abs(node1['y'] - node2['y']) < 0.4:
                    con = ConnectionPatch((node1['x'], node1['y']), (node2['x'], node2['y']),
                                        "data", "data", arrowstyle="-", shrinkA=10, shrinkB=10,
                                        mutation_scale=10, fc=self.colors['text'], alpha=0.3, linewidth=1)
                    ax.add_artist(con)

        # Draw nodes
        for node in nodes:
            circle = plt.Circle((node['x'], node['y']), 0.08, facecolor=node['color'],
                              alpha=0.9, edgecolor=self.colors['text'], linewidth=3)
            ax.add_patch(circle)

            # Node label
            ax.text(node['x'], node['y'], node['name'], ha='center', va='center',
                   fontsize=11, fontweight='bold', color='white')

            # Sub-connections
            y_offset = node['y'] - 0.12
            for connection in node['connections'][:2]:  # Show only first 2 for space
                ax.text(node['x'], y_offset, f"• {connection}", ha='center', va='center',
                       fontsize=8, color=self.colors['text'])
                y_offset -= 0.02

        # Draw central node
        central_circle = plt.Circle((central_node['x'], central_node['y']), 0.1,
                                  facecolor=central_node['color'], alpha=0.9,
                                  edgecolor=self.colors['primary'], linewidth=4)
        ax.add_patch(central_circle)
        ax.text(central_node['x'], central_node['y'], central_node['name'],
               ha='center', va='center', fontsize=12, fontweight='bold', color='white')

        # Add web background pattern (subtle)
        for angle in range(0, 360, 45):
            x = 0.5 + 0.4 * np.cos(np.radians(angle))
            y = 0.5 + 0.4 * np.sin(np.radians(angle))
            ax.plot([0.5, x], [0.5, y], color=self.colors['text'], alpha=0.1, linewidth=1)

        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')

        # Add title
        plt.title('21st Century Health Web\nInterconnected Modern Health Determinants',
                 fontsize=20, fontweight='bold', color=self.colors['primary'], pad=30)

        # Add subtitle
        plt.text(0.5, 0.05, 'Systems Thinking Approach to Modern Health Challenges',
                ha='center', va='center', fontsize=14, color=self.colors['secondary'],
                style='italic')

        # Save the plot
        plt.tight_layout()
        output_path = self.output_dir / "21st_century_health_web.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()

        print(f"Created: {output_path}")
        return output_path

    def generate_all_visualizations(self):
        """Generate all PNG visualizations"""
        print("Generating PNG visualizations for Health Dimensions PPTX...")

        visualizations = []

        print("\n1. Creating Health Metrics Pyramid...")
        visualizations.append(self.create_health_metrics_pyramid())

        print("\n2. Creating Park's Five Pillars...")
        visualizations.append(self.create_parks_five_pillars())

        print("\n3. Creating Flourishing Health Spectrum...")
        visualizations.append(self.create_flourishing_health_spectrum())

        print("\n4. Creating 21st Century Health Web...")
        visualizations.append(self.create_21st_century_health_web())

        print(f"\n[SUCCESS] Generated {len(visualizations)} PNG visualizations in {self.output_dir}/")
        print("\nFiles created:")
        for viz in visualizations:
            print(f"- {viz.name}")

        print("\nReady for PPTX integration!")
        return visualizations

def main():
    """Main function"""
    try:
        generator = HealthVisualizationsGenerator()
        visualizations = generator.generate_all_visualizations()

        # Print summary
        print(f"\n{'='*60}")
        print("PNG VISUALIZATIONS CREATED SUCCESSFULLY")
        print(f"{'='*60}")
        print(f"Location: {generator.output_dir}/")
        print(f"Files: {len(visualizations)} PNG files")
        print("\nUse these PNGs in your PowerPoint presentations:")
        print("- Health Metrics Pyramid: health_metrics_pyramid.png")
        print("- Park's Five Pillars: parks_five_pillars.png")
        print("- Flourishing Health Spectrum: flourishing_health_spectrum.png")
        print("- 21st Century Health Web: 21st_century_health_web.png")
        print(f"{'='*60}")

    except ImportError as e:
        print(f"[ERROR] Missing required library: {e}")
        print("Install required packages:")
        print("pip install matplotlib numpy")
        exit(1)
    except Exception as e:
        print(f"[ERROR] generating visualizations: {e}")
        exit(1)

if __name__ == "__main__":
    main()
