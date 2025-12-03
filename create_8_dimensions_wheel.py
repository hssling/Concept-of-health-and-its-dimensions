#!/usr/bin/env python3
"""
8 Dimensions Health Wheel PNG Generator
Creates a circular wheel visualization of all 8 health dimensions
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from pathlib import Path

# Set style for professional-looking plots
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 12
plt.rcParams['axes.labelsize'] = 14
plt.rcParams['axes.titlesize'] = 16
plt.rcParams['xtick.labelsize'] = 12
plt.rcParams['ytick.labelsize'] = 12

class HealthWheelGenerator:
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
            'text': '#2C3E50'
        }

    def create_8_dimensions_wheel(self):
        """Create 8 Dimensions Health Wheel visualization"""
        fig, ax = plt.subplots(1, 1, figsize=(12, 12))
        fig.patch.set_facecolor('white')

        # Define all 8 dimensions
        dimensions = [
            {'name': 'Physical', 'angle': 0, 'color': self.colors['physical'],
             'description': 'Body systems,\nfitness, nutrition'},
            {'name': 'Mental', 'angle': 45, 'color': self.colors['mental'],
             'description': 'Cognitive function,\nmemory, concentration'},
            {'name': 'Emotional', 'angle': 90, 'color': self.colors['emotional'],
             'description': 'Feelings, mood,\nstress management'},
            {'name': 'Social', 'angle': 135, 'color': self.colors['social'],
             'description': 'Relationships,\ncommunity, support'},
            {'name': 'Spiritual', 'angle': 180, 'color': self.colors['spiritual'],
             'description': 'Purpose, meaning,\ninner peace'},
            {'name': 'Environmental', 'angle': 225, 'color': self.colors['environmental'],
             'description': 'Surroundings,\nnature, habitat'},
            {'name': 'Occupational', 'angle': 270, 'color': self.colors['occupational'],
             'description': 'Work satisfaction,\nbalance, productivity'},
            {'name': 'Intellectual', 'angle': 315, 'color': self.colors['intellectual'],
             'description': 'Learning, creativity,\nmental stimulation'}
        ]

        # Draw the wheel segments
        for i, dim in enumerate(dimensions):
            # Calculate segment angles (45 degrees each for 8 segments)
            start_angle = dim['angle'] - 22.5  # Half of 45 degrees
            end_angle = dim['angle'] + 22.5

            # Create wedge
            wedge = patches.Wedge((0, 0), 0.8, start_angle, end_angle,
                                facecolor=dim['color'], alpha=0.8,
                                edgecolor=self.colors['text'], linewidth=2)
            ax.add_patch(wedge)

            # Add dimension name
            text_angle = dim['angle']
            text_radius = 0.6
            x = text_radius * np.cos(np.radians(text_angle))
            y = text_radius * np.sin(np.radians(text_angle))

            ax.text(x, y, dim['name'], ha='center', va='center',
                   fontsize=11, fontweight='bold', color='white',
                   rotation=text_angle + 90 if -90 <= text_angle <= 90 else text_angle - 90)

            # Add description
            desc_radius = 0.45
            desc_x = desc_radius * np.cos(np.radians(text_angle))
            desc_y = desc_radius * np.sin(np.radians(text_angle))

            ax.text(desc_x, desc_y, dim['description'], ha='center', va='center',
                   fontsize=7, color=self.colors['text'],
                   rotation=text_angle + 90 if -90 <= text_angle <= 90 else text_angle - 90)

        # Draw center circle
        center_circle = plt.Circle((0, 0), 0.2, facecolor=self.colors['primary'],
                                 alpha=0.9, edgecolor=self.colors['text'], linewidth=3)
        ax.add_patch(center_circle)

        # Add center text
        ax.text(0, 0.05, 'Holistic\nHealth', ha='center', va='center',
               fontsize=14, fontweight='bold', color='white')
        ax.text(0, -0.05, '& Well-being', ha='center', va='center',
               fontsize=10, color='white')

        # Draw outer ring
        outer_circle = plt.Circle((0, 0), 0.85, facecolor='none',
                                edgecolor=self.colors['text'], linewidth=3)
        ax.add_patch(outer_circle)

        # Add connecting lines between segments
        for i in range(len(dimensions)):
            angle = dimensions[i]['angle']
            x1 = 0.2 * np.cos(np.radians(angle))
            y1 = 0.2 * np.sin(np.radians(angle))
            x2 = 0.8 * np.cos(np.radians(angle))
            y2 = 0.8 * np.sin(np.radians(angle))

            ax.plot([x1, x2], [y1, y2], color=self.colors['text'],
                   linewidth=1, alpha=0.5)

        ax.set_xlim(-1, 1)
        ax.set_ylim(-1, 1)
        ax.axis('off')

        # Add title
        plt.title('8 Dimensions of Health Wheel\nComplete Holistic Health Framework',
                 fontsize=18, fontweight='bold', color=self.colors['primary'], pad=20)

        # Save the plot
        plt.tight_layout()
        output_path = self.output_dir / "8_dimensions_wheel.png"
        plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()

        print(f"Created: {output_path}")
        return output_path

def main():
    """Main function"""
    try:
        generator = HealthWheelGenerator()
        visualization = generator.create_8_dimensions_wheel()

        print("\n=================================================================")
        print("8 DIMENSIONS HEALTH WHEEL CREATED SUCCESSFULLY")
        print("=================================================================")
        print(f"Location: {generator.output_dir}/")
        print("File: 8_dimensions_wheel.png")
        print("\nAll 8 Dimensions included:")
        print("- Physical: Body systems, fitness, nutrition")
        print("- Mental: Cognitive function, memory, concentration")
        print("- Emotional: Feelings, mood, stress management")
        print("- Social: Relationships, community, support")
        print("- Spiritual: Purpose, meaning, inner peace")
        print("- Environmental: Surroundings, nature, habitat")
        print("- Occupational: Work satisfaction, balance, productivity")
        print("- Intellectual: Learning, creativity, mental stimulation")
        print("=================================================================")

    except ImportError as e:
        print(f"[ERROR] Missing required library: {e}")
        print("Install required packages:")
        print("pip install matplotlib numpy")
        exit(1)
    except Exception as e:
        print(f"[ERROR] generating visualization: {e}")
        exit(1)

if __name__ == "__main__":
    main()
