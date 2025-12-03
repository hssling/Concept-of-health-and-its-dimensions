#!/usr/bin/env python3
"""
Interactive PowerPoint Presentation Creator for Health Dimensions
Creates a comprehensive PowerPoint presentation with rich visual content
"""

import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.chart import XL_CHART_TYPE
from pptx.chart.data import ChartData

class HealthDimensionsPPTX:
    def __init__(self):
        self.prs = Presentation()
        self.colors = {
            'physical': RGBColor(255, 107, 107),
            'mental': RGBColor(255, 211, 61),
            'emotional': RGBColor(255, 142, 83),
            'social': RGBColor(78, 205, 196),
            'spiritual': RGBColor(168, 230, 207),
            'environmental': RGBColor(69, 183, 209),
            'occupational': RGBColor(247, 220, 111),
            'intellectual': RGBColor(133, 193, 233),
            'primary': RGBColor(44, 62, 80),
            'secondary': RGBColor(52, 73, 94),
            'success': RGBColor(39, 174, 96),
            'warning': RGBColor(241, 196, 15),
            'danger': RGBColor(231, 76, 60)
        }

    def add_title_slide(self):
        """Create the title slide"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[0])
        title = slide.shapes.title
        subtitle = slide.placeholders[1]

        title.text = "Health and Its Dimensions"
        subtitle.text = "A Comprehensive Approach to Medical Education\n\nDr Siddalingaiah H S\nProfessor, Community Medicine\nSIMSRH, Tumkur"

        # Style the title
        title_tf = title.text_frame
        title_tf.paragraphs[0].font.size = Pt(44)
        title_tf.paragraphs[0].font.color.rgb = self.colors['primary']

        return slide

    def add_learning_objectives(self):
        """Create learning objectives slide"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide.shapes

        title_shape = shapes.title
        title_shape.text = "Learning Objectives"

        # Add objectives as bullet points
        objectives = [
            "Define health according to WHO and contemporary frameworks",
            "Describe the historical evolution of health concepts",
            "Identify and explain the eight dimensions of health",
            "Understand interconnections between health dimensions",
            "Apply holistic health concepts in clinical scenarios"
        ]

        left = Inches(1)
        top = Inches(2)
        width = Inches(8)
        height = Inches(0.5)

        for i, obj in enumerate(objectives):
            txBox = slide.shapes.add_textbox(left, top + i * Inches(0.8), width, height)
            tf = txBox.text_frame
            tf.text = f"• {obj}"
            tf.paragraphs[0].font.size = Pt(24)

        return slide

    def add_health_wheel_slide(self):
        """Create interactive health wheel slide"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide.shapes

        title_shape = shapes.title
        title_shape.text = "Interactive Health Dimensions Wheel"

        # Add description
        left = Inches(1)
        top = Inches(2)
        width = Inches(8)
        height = Inches(1)

        txBox = slide.shapes.add_textbox(left, top, width, height)
        tf = txBox.text_frame
        tf.text = "Rate yourself across all eight health dimensions using the interactive wheel below."
        tf.paragraphs[0].font.size = Pt(20)

        # Add placeholder for interactive wheel
        wheel_box = slide.shapes.add_textbox(Inches(2), Inches(3.5), Inches(6), Inches(4))
        wheel_tf = wheel_box.text_frame
        wheel_tf.text = "[Interactive Health Wheel]\n\nClick here to access the interactive assessment tool"
        wheel_tf.paragraphs[0].font.size = Pt(18)
        wheel_tf.paragraphs[0].font.color.rgb = self.colors['primary']

        return slide

    def add_case_study_slide(self):
        """Create case study slide"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide.shapes

        title_shape = shapes.title
        title_shape.text = "Clinical Case Study: Mrs. Sharma"

        # Patient information
        patient_info = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(2))
        tf = patient_info.text_frame
        tf.text = "Patient Profile:\n• 52-year-old teacher\n• Presenting: Fatigue and headaches (3 months)\n• Medical History: Hypertension, mild anemia\n• Social: Divorced, single mother\n• Occupational: High school teacher (heavy workload)"

        # Affected dimensions
        dimensions_box = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(8), Inches(3))
        dim_tf = dimensions_box.text_frame
        dim_tf.text = "Affected Health Dimensions:\n\n• Physical: Hypertension, anemia, fatigue\n• Mental: Concentration difficulties\n• Emotional: Overwhelmed, stressed\n• Social: Limited support network\n• Occupational: Work-life imbalance\n• Environmental: Urban pollution, noise"

        return slide

    def add_quiz_slide(self):
        """Create interactive quiz slide"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide.shapes

        title_shape = shapes.title
        title_shape.text = "Interactive Knowledge Quiz"

        # Quiz question
        question_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(1))
        q_tf = question_box.text_frame
        q_tf.text = "Question: Which dimension focuses on cognitive abilities and mental clarity?"
        q_tf.paragraphs[0].font.size = Pt(24)
        q_tf.paragraphs[0].font.bold = True

        # Answer options
        options = ["Physical - Body functioning", "Mental - Cognitive abilities", "Emotional - Feelings regulation", "Social - Relationships"]
        correct_answer = 1  # Index of correct answer

        for i, option in enumerate(options):
            opt_box = slide.shapes.add_textbox(Inches(1.5), Inches(3.5 + i * 0.8), Inches(7), Inches(0.6))
            opt_tf = opt_box.text_frame
            opt_tf.text = f"{chr(65 + i)}. {option}"  # A, B, C, D
            opt_tf.paragraphs[0].font.size = Pt(20)

            # Highlight correct answer
            if i == correct_answer:
                opt_tf.paragraphs[0].font.color.rgb = self.colors['success']
                opt_tf.paragraphs[0].font.bold = True

        return slide

    def add_summary_slide(self):
        """Create summary slide"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide.shapes

        title_shape = shapes.title
        title_shape.text = "Module Summary & Key Takeaways"

        # Key points
        summary_points = [
            "Health is multidimensional with eight interconnected dimensions",
            "All dimensions interact and influence each other",
            "Holistic medical practice treats the whole person",
            "Multiple assessment methods provide comprehensive evaluation",
            "Cultural context shapes health perceptions and practices"
        ]

        left = Inches(1)
        top = Inches(2)
        width = Inches(8)
        height = Inches(0.5)

        for i, point in enumerate(summary_points):
            txBox = slide.shapes.add_textbox(left, top + i * Inches(0.8), width, height)
            tf = txBox.text_frame
            tf.text = f"• {point}"
            tf.paragraphs[0].font.size = Pt(20)

        return slide

    def add_contact_slide(self):
        """Create contact information slide"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide.shapes

        title_shape = shapes.title
        title_shape.text = "Contact Information & Resources"

        # Contact details
        contact_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(3))
        contact_tf = contact_box.text_frame
        contact_tf.text = """Created by: Dr Siddalingaiah H S
Position: Professor, Community Medicine
Institution: SIMSRH, Tumkur
Email: hssling@yahoo.com
Phone: 8941087719

Questions? Feedback? Suggestions?
We're here to help you learn!"""

        contact_tf.paragraphs[0].font.size = Pt(18)

        return slide

    def add_health_disease_concepts(self):
        """Create slides on health and disease concepts"""
        # Slide 1: What is Health?
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide1.shapes
        title_shape = shapes.title
        title_shape.text = "What is Health?"

        content = slide1.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Traditional View:
• Absence of disease or infirmity
• Physical fitness only
• Biomedical focus

Contemporary View:
• Complete physical, mental, social well-being (WHO, 1948)
• Dynamic adaptability (Huber et al., 2011)
• Ability to self-manage (Bircher, 2005)
• Holistic, multidimensional approach"""

        # Slide 2: What is Disease?
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide2.shapes
        title_shape = shapes.title
        title_shape.text = "What is Disease?"

        content = slide2.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Biomedical Model:
• Disease as biological dysfunction
• Pathological changes in organs/tissues
• Focus on diagnosis and treatment

Biopsychosocial Model (Engel, 1977):
• Biological factors
• Psychological factors
• Social factors
• Multifactorial causation

Salutogenic Approach (Antonovsky, 1979):
• Focus on health creation
• Sense of coherence
• Resistance to disease"""

        return [slide1, slide2]

    def add_historical_evolution(self):
        """Create slides on historical evolution with rich visual timeline"""
        slides = []

        # Timeline slide with visual elements
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide1.shapes
        title_shape = shapes.title
        title_shape.text = "Historical Evolution of Health Concepts"

        # Create visual timeline with periods
        periods = [
            ("🏛️ Ancient Times\nPre-500 BCE", "Supernatural & religious healing"),
            ("⛪ Middle Ages\n500-1500 CE", "Church-dominated healthcare"),
            ("🔬 Scientific Revolution\n1500-1800", "Anatomical discoveries"),
            ("🏭 Modern Era\n1800-1948", "Industrial medicine"),
            ("🌍 Contemporary\n1948-Present", "WHO definition & holistic approaches")
        ]

        for i, (period, desc) in enumerate(periods):
            period_box = slide1.shapes.add_textbox(Inches(0.5 + i * 1.8), Inches(1.5), Inches(1.5), Inches(1.5))
            period_tf = period_box.text_frame
            period_tf.text = f"{period}\n\n{desc}"
            period_tf.paragraphs[0].font.size = Pt(12)

        # Key milestones slide with visual cards
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide2.shapes
        title_shape = shapes.title
        title_shape.text = "Key Milestones in Health Concepts"

        milestones = [
            ("1948", "WHO Definition", "Complete well-being concept"),
            ("1977", "Biopsychosocial Model", "Engel's integrated approach"),
            ("1979", "Salutogenic Approach", "Antonovsky's health focus"),
            ("1986", "Ottawa Charter", "Health promotion framework"),
            ("2011", "Dynamic Health", "Huber's adaptability concept"),
            ("2020s", "Planetary Health", "Human-ecosystem integration")
        ]

        for i, (year, title, desc) in enumerate(milestones):
            row = i // 2
            col = i % 2
            milestone_box = slide2.shapes.add_textbox(
                Inches(0.5 + col * 4.5), Inches(1.5 + row * 1.8), Inches(4), Inches(1.5)
            )
            milestone_tf = milestone_box.text_frame
            milestone_tf.text = f"📅 {year}: {title}\n{desc}"
            milestone_tf.paragraphs[0].font.size = Pt(14)
            milestone_tf.paragraphs[0].font.bold = True

        slides.extend([slide1, slide2])
        return slides

    def add_wellness_concept(self):
        """Create slides on the concept of wellness"""
        slides = []

        # Wellness definition slide
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide1.shapes
        title_shape = shapes.title
        title_shape.text = "The Concept of Wellness"

        wellness_def = slide1.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = wellness_def.text_frame
        tf.text = """Wellness vs. Illness:
• Wellness: Active pursuit of health and vitality
• Illness: Reactive response to disease
• Wellness: Holistic approach to optimal living
• Illness: Focus on disease treatment

Dimensions of Wellness:
• Physical: Fitness, nutrition, rest
• Emotional: Stress management, relationships
• Mental: Learning, creativity, problem-solving
• Social: Community, support networks
• Spiritual: Purpose, meaning, values
• Environmental: Sustainable living
• Occupational: Work satisfaction, balance"""

        # Wellness models slide
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide2.shapes
        title_shape = shapes.title
        title_shape.text = "Models of Wellness"

        models = slide2.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = models.text_frame
        tf.text = """Dunn's High-Level Wellness (1959):
• High-level wellness as a way of life
• Positive health not just absence of disease
• Environmental and personal factors

Ardell's Six Dimensions (1977):
• Self-responsibility
• Nutritional awareness
• Stress management
• Physical fitness
• Environmental sensitivity

Hettler's Six Dimensions (1976):
• Physical, Emotional, Intellectual
• Social, Occupational, Spiritual

Contemporary Wellness:
• Integrative approach
• Prevention-focused
• Quality of life enhancement"""

        slides.extend([slide1, slide2])
        return slides

    def add_health_dimensions_detailed(self):
        """Create detailed slides on all eight health dimensions"""
        slides = []

        dimensions_data = [
            ("Physical Health", "Body functioning, fitness, disease prevention",
             ["Cardiovascular fitness", "Muscular strength & endurance", "Flexibility & mobility",
              "Nutritional status", "Sleep quality", "Disease prevention", "Regular health screenings"]),

            ("Mental Health", "Cognitive abilities, thinking, memory",
             ["Information processing", "Memory & concentration", "Decision-making", "Problem-solving",
              "Critical thinking", "Learning capacity", "Cognitive flexibility"]),

            ("Emotional Health", "Feelings, regulation, resilience",
             ["Emotional awareness", "Self-regulation", "Resilience", "Stress management",
              "Empathy", "Emotional intelligence", "Positive relationships"]),

            ("Social Health", "Relationships, support, community",
             ["Family relationships", "Friendships", "Community involvement", "Communication skills",
              "Social support networks", "Cultural integration", "Conflict resolution"]),

            ("Spiritual Health", "Purpose, meaning, transcendence",
             ["Personal values", "Sense of purpose", "Life meaning", "Ethical framework",
              "Connection to others", "Transcendence", "Inner peace"]),

            ("Environmental Health", "Surroundings, nature, habitat",
             ["Physical environment", "Air & water quality", "Housing conditions", "Green spaces",
              "Climate adaptation", "Sustainable living", "Environmental awareness"]),

            ("Occupational Health", "Work satisfaction, balance, productivity",
             ["Job satisfaction", "Work-life balance", "Career development", "Workplace safety",
              "Professional relationships", "Skill utilization", "Workplace wellness"]),

            ("Intellectual Health", "Learning, creativity, mental stimulation",
             ["Lifelong learning", "Critical thinking", "Creativity & innovation", "Cultural knowledge",
              "Mental stimulation", "Problem-solving", "Intellectual curiosity"])
        ]

        for dim_name, dim_desc, components in dimensions_data:
            slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
            shapes = slide.shapes
            title_shape = shapes.title
            title_shape.text = f"{dim_name} Dimension"

            content = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
            tf = content.text_frame
            tf.text = f"Definition: {dim_desc}\n\nKey Components:"
            for component in components:
                tf.text += f"\n• {component}"

            slides.append(slide)

        return slides

    def add_health_determinants(self):
        """Create slides on determinants of health and disease"""
        slides = []

        # Individual determinants slide
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide1.shapes
        title_shape = shapes.title
        title_shape.text = "Determinants of Health and Disease"

        individual_det = slide1.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = individual_det.text_frame
        tf.text = """Individual/Biologic Determinants:
• Age and genetic factors
• Sex and hormonal influences
• Nutritional status
• Physical fitness level
• Immunologic competence
• Personal health behaviors
• Coping skills and resilience

Behavioral Determinants:
• Tobacco and alcohol use
• Dietary patterns
• Physical activity levels
• Sexual behaviors
• Adherence to medical regimens
• Safety practices"""

        # Social and environmental determinants slide
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide2.shapes
        title_shape = shapes.title
        title_shape.text = "Social & Environmental Determinants"

        social_det = slide2.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = social_det.text_frame
        tf.text = """Social Determinants:
• Education and literacy
• Employment and working conditions
• Income and social status
• Social support networks
• Culture and ethnicity
• Gender roles and expectations

Environmental Determinants:
• Physical environment quality
• Housing conditions
• Transportation access
• Air and water quality
• Climate and weather patterns
• Built environment design

Economic & Political Determinants:
• Healthcare access and quality
• Public health policies
• Economic stability
• Social welfare systems"""

        # Disease causation models slide
        slide3 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide3.shapes
        title_shape = shapes.title
        title_shape.text = "Models of Disease Causation"

        causation = slide3.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = causation.text_frame
        tf.text = """Single Cause Model:
• One factor causes disease
• Example: Germ theory of infection
• Limited applicability

Multifactorial Causation:
• Multiple factors interact
• Web of causation model
• Epidemiologic triad

Ecologic Model:
• Individual, interpersonal, organizational
• Community and policy levels
• Socio-ecological framework

Life Course Approach:
• Early life influences
• Cumulative exposures
• Critical periods and pathways"""

        slides.extend([slide1, slide2, slide3])
        return slides

    def create_presentation(self):
        """Create the complete comprehensive presentation"""
        print("Creating Comprehensive Health and Disease Concepts Presentation...")

        # Add all slides in logical order
        self.add_title_slide()
        self.add_learning_objectives()

        # Core concepts
        health_disease_slides = self.add_health_disease_concepts()
        evolution_slides = self.add_historical_evolution()
        wellness_slides = self.add_wellness_concept()

        # Dimensions and determinants
        dimensions_slides = self.add_health_dimensions_detailed()
        determinants_slides = self.add_health_determinants()

        # Interactive and assessment slides
        self.add_health_wheel_slide()
        self.add_case_study_slide()
        self.add_quiz_slide()
        self.add_summary_slide()
        self.add_contact_slide()

        # Save the presentation
        output_file = "Comprehensive_Health_Disease_Presentation.pptx"
        self.prs.save(output_file)

        total_slides = len(self.prs.slides)
        print(f"✓ Comprehensive presentation created successfully: {output_file}")
        print(f"✓ Total slides: {total_slides}")
        print("\nPresentation Structure:")
        print("• Title & Objectives: 2 slides")
        print("• Health & Disease Concepts: 2 slides")
        print("• Historical Evolution: 2 slides")
        print("• Wellness Concepts: 2 slides")
        print("• Health Dimensions (8): 8 slides")
        print("• Health Determinants: 3 slides")
        print("• Interactive Elements: 3 slides")
        print("• Summary & Contact: 2 slides")

        print("\nNext steps:")
        print("1. Open the PowerPoint file")
        print("2. Add animations and transitions")
        print("3. Insert interactive elements (hyperlinks, action buttons)")
        print("4. Customize colors and fonts as needed")
        print("5. Add embedded media if desired")

        return output_file

def main():
    """Main function"""
    try:
        pptx_creator = HealthDimensionsPPTX()
        output_file = pptx_creator.create_presentation()
        print(f"\n🎉 Interactive PowerPoint presentation created: {output_file}")

        # Try to open the file
        if os.name == 'nt':  # Windows
            os.startfile(output_file)
        elif os.name == 'posix':  # macOS/Linux
            os.system(f"open {output_file}")

    except ImportError:
        print("❌ Error: python-pptx library not found.")
        print("Install it using: pip install python-pptx")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error creating presentation: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
