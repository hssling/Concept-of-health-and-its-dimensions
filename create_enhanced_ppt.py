#!/usr/bin/env python3
"""
Create Enhanced Comprehensive Health and Disease Presentation
Creates a complete PPTX with all content sections
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

class EnhancedHealthPPTX:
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

        title.text = "Concept of Health and Its Dimensions"
        subtitle.text = "Comprehensive Presentation on Health Determinants and Modern Health Challenges\n\nDr Siddalingaiah H S\nProfessor, Community Medicine\nSIMSRH, Tumkur"

        # Style the title
        title_tf = title.text_frame
        title_tf.paragraphs[0].font.size = Pt(44)
        title_tf.paragraphs[0].font.color.rgb = self.colors['primary']
        title_tf.paragraphs[0].font.bold = True

        # Style the subtitle
        subtitle_tf = subtitle.text_frame
        for paragraph in subtitle_tf.paragraphs:
            paragraph.font.size = Pt(24)
            paragraph.font.color.rgb = self.colors['secondary']

        return slide

    def add_learning_objectives(self):
        """Create learning objectives slide"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide.shapes

        title_shape = shapes.title
        title_shape.text = "Learning Objectives"
        title_tf = title_shape.text_frame
        title_tf.paragraphs[0].font.size = Pt(36)
        title_tf.paragraphs[0].font.color.rgb = self.colors['primary']
        title_tf.paragraphs[0].font.bold = True

        # Create main content textbox
        content_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(5))
        tf = content_box.text_frame
        tf.word_wrap = True

        # Add objectives as properly formatted bullet points
        objectives = [
            ("Define health according to WHO and contemporary frameworks", self.colors['physical']),
            ("Describe the historical evolution of health concepts", self.colors['mental']),
            ("Identify and explain the eight dimensions of health", self.colors['emotional']),
            ("Understand interconnections between health dimensions", self.colors['social']),
            ("Apply holistic health concepts in clinical scenarios", self.colors['spiritual']),
            ("Analyze epidemiological indicators and health determinants", self.colors['environmental']),
            ("Evaluate well-being and positive health approaches", self.colors['occupational']),
            ("Integrate modern determinants in health assessment", self.colors['intellectual'])
        ]

        for i, (obj, color) in enumerate(objectives):
            p = tf.add_paragraph()
            p.text = f"• {obj}"
            p.font.size = Pt(22)
            p.font.color.rgb = color
            p.font.bold = True
            p.space_after = Pt(12)

        return slide

    def add_health_disease_concepts(self):
        """Create slides on health and disease concepts"""
        slides = []

        # What is Health?
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide1.shapes
        title_shape = shapes.title
        title_shape.text = "What is Health?"
        title_tf = title_shape.text_frame
        title_tf.paragraphs[0].font.size = Pt(36)
        title_tf.paragraphs[0].font.color.rgb = self.colors['primary']
        title_tf.paragraphs[0].font.bold = True

        # Create structured content with proper formatting
        content_box = slide1.shapes.add_textbox(Inches(1), Inches(1.8), Inches(8), Inches(5))
        tf = content_box.text_frame
        tf.word_wrap = True

        # Traditional View section
        p1 = tf.add_paragraph()
        p1.text = "Traditional View:"
        p1.font.size = Pt(24)
        p1.font.color.rgb = self.colors['warning']
        p1.font.bold = True
        p1.space_after = Pt(8)

        traditional_items = [
            "Absence of disease or infirmity",
            "Physical fitness only",
            "Biomedical focus"
        ]
        for item in traditional_items:
            p = tf.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(20)
            p.font.color.rgb = self.colors['secondary']
            p.space_after = Pt(6)

        # Contemporary View section
        p2 = tf.add_paragraph()
        p2.text = "Contemporary View:"
        p2.font.size = Pt(24)
        p2.font.color.rgb = self.colors['success']
        p2.font.bold = True
        p2.space_after = Pt(8)

        contemporary_items = [
            "Complete physical, mental, social well-being (WHO, 1948)",
            "Dynamic adaptability (Huber et al., 2011)",
            "Ability to self-manage (Bircher, 2005)",
            "Holistic, multidimensional approach"
        ]
        for item in contemporary_items:
            p = tf.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(20)
            p.font.color.rgb = self.colors['secondary']
            p.space_after = Pt(6)

        # Eight Dimensions section
        p3 = tf.add_paragraph()
        p3.text = "Eight Dimensions of Health:"
        p3.font.size = Pt(24)
        p3.font.color.rgb = self.colors['primary']
        p3.font.bold = True
        p3.space_after = Pt(8)

        dimensions = ["Physical", "Mental", "Emotional", "Social", "Spiritual", "Environmental", "Occupational", "Intellectual"]
        dim_text = "• " + ", ".join(dimensions[:4]) + "\n• " + ", ".join(dimensions[4:])
        p4 = tf.add_paragraph()
        p4.text = dim_text
        p4.font.size = Pt(20)
        p4.font.color.rgb = self.colors['secondary']

        # What is Disease?
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide2.shapes
        title_shape = shapes.title
        title_shape.text = "What is Disease?"
        title_tf = title_shape.text_frame
        title_tf.paragraphs[0].font.size = Pt(36)
        title_tf.paragraphs[0].font.color.rgb = self.colors['danger']
        title_tf.paragraphs[0].font.bold = True

        content_box = slide2.shapes.add_textbox(Inches(1), Inches(1.8), Inches(8), Inches(5))
        tf = content_box.text_frame
        tf.word_wrap = True

        # Biomedical Model section
        p1 = tf.add_paragraph()
        p1.text = "Biomedical Model:"
        p1.font.size = Pt(24)
        p1.font.color.rgb = self.colors['physical']
        p1.font.bold = True
        p1.space_after = Pt(8)

        biomedical_items = [
            "Disease as biological dysfunction",
            "Pathological changes in organs/tissues",
            "Focus on diagnosis and treatment"
        ]
        for item in biomedical_items:
            p = tf.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(20)
            p.font.color.rgb = self.colors['secondary']
            p.space_after = Pt(6)

        # Biopsychosocial Model section
        p2 = tf.add_paragraph()
        p2.text = "Biopsychosocial Model (Engel, 1977):"
        p2.font.size = Pt(24)
        p2.font.color.rgb = self.colors['mental']
        p2.font.bold = True
        p2.space_after = Pt(8)

        biopsychosocial_items = [
            "Biological factors",
            "Psychological factors",
            "Social factors",
            "Multifactorial causation"
        ]
        for item in biopsychosocial_items:
            p = tf.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(20)
            p.font.color.rgb = self.colors['secondary']
            p.space_after = Pt(6)

        # Salutogenic Approach section
        p3 = tf.add_paragraph()
        p3.text = "Salutogenic Approach (Antonovsky, 1979):"
        p3.font.size = Pt(24)
        p3.font.color.rgb = self.colors['emotional']
        p3.font.bold = True
        p3.space_after = Pt(8)

        salutogenic_items = [
            "Focus on health creation",
            "Sense of coherence",
            "Resistance to disease"
        ]
        for item in salutogenic_items:
            p = tf.add_paragraph()
            p.text = f"• {item}"
            p.font.size = Pt(20)
            p.font.color.rgb = self.colors['secondary']
            p.space_after = Pt(6)

        slides.extend([slide1, slide2])
        return slides

    def add_epidemiological_indicators(self):
        """Add epidemiological indicators slides"""
        slides = []

        # Epidemiological Indicators Overview
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        title_shape = slide1.shapes.title
        title_shape.text = "Epidemiological Indicators"

        content = slide1.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Epidemiological indicators provide quantitative measures to assess health status at population and individual levels.

Key Categories:
• Mortality Indicators (CDR, IMR, Age-specific rates)
• Morbidity Indicators (Incidence, Prevalence, DALYs)
• Health Status Indicators (Life expectancy, HALE)
• Healthcare System Indicators (Hospitalization, Physician ratios)

Clinical Relevance: Guide risk stratification and preventive strategies"""

        # Mortality Indicators
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        title_shape = slide2.shapes.title
        title_shape.text = "Mortality Indicators"

        content = slide2.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Crude Death Rate (CDR):
• Total deaths per 1,000 population annually
• Formula: CDR = (Total deaths / Population) × 1,000
• Limitations: Affected by age structure

Infant Mortality Rate (IMR):
• Deaths under 1 year per 1,000 live births
• WHO Target: <30 per 1,000
• Sensitive indicator of healthcare quality

Age-Specific Death Rates:
• Death rates for specific age groups
• Identify vulnerable populations

Maternal Mortality Ratio (MMR):
• Maternal deaths per 100,000 live births
• SDG Target: <70 per 100,000"""

        # Morbidity and Health Status
        slide3 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        title_shape = slide3.shapes.title
        title_shape.text = "Morbidity & Health Status Indicators"

        content = slide3.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Incidence Rate:
• New cases per population at risk
• Formula: Incidence = (New cases / Population at risk) × multiplier

Prevalence Rate:
• Total existing cases (old + new)
• Point prevalence vs. Period prevalence

DALYs (Disability-Adjusted Life Years):
• Combines mortality and disability burden
• YLL + YLD formula

Life Expectancy & HALE:
• Average years lived in good health
• SDG 3 monitoring indicator

Health Status Indicators:
• Self-reported health status
• Functional status measures
• Quality of life assessments"""

        slides.extend([slide1, slide2, slide3])
        return slides

    def add_health_determinants(self):
        """Create slides on determinants of health and disease"""
        slides = []

        # Individual determinants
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

        # Social and environmental determinants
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

        # Park's Five Categories
        slide3 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide3.shapes
        title_shape = shapes.title
        title_shape.text = "Park's Five Categories of Health Determinants"

        content = slide3.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Park's Textbook of Preventive and Social Medicine (Chapter 2) outlines five major categories:

1. Hereditary Factors
• Genetic predisposition and familial patterns
• Chromosomal abnormalities and single gene disorders

2. Environmental Factors
• Physical, chemical, biological, and social environment
• Air quality, water contamination, housing conditions

3. Nutritional Factors
• Macronutrient balance and micronutrient deficiency
• Dietary patterns and nutritional status

4. Lifestyle Factors
• Tobacco use, alcohol consumption, physical activity
• Sleep patterns and stress management

5. Health Services
• Primary healthcare access and quality
• Preventive services and healthcare financing

Clinical Applications:
• Comprehensive health assessment framework
• Risk stratification and prevention strategies"""

        # Disease causation models
        slide4 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide4.shapes
        title_shape = shapes.title
        title_shape.text = "Models of Disease Causation"

        causation = slide4.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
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

        slides.extend([slide1, slide2, slide3, slide4])
        return slides

    def add_wellbeing_positive_health(self):
        """Add well-being and positive health slides"""
        slides = []

        # Positive Health Framework
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        title_shape = slide1.shapes.title
        title_shape.text = "Well-being and Positive Health"

        content = slide1.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Positive health extends beyond disease absence to encompass optimal functioning, life satisfaction, and flourishing.

Key Concepts:
• Health Assets: Individual and community resources
• Resilience: Capacity to adapt and thrive despite adversity
• Flourishing: Optimal psychological and social functioning
• Salutogenesis: Focus on health-promoting factors

WHO's Evolution:
• 1948: "Complete physical, mental, social well-being"
• Contemporary: Dynamic capability for adaptation and self-management (Huber et al., 2011)"""

        # Well-being Assessment Tools
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        title_shape = slide2.shapes.title
        title_shape.text = "Well-being Assessment Tools"

        content = slide2.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Subjective Well-being Measures:
• WHO-5 Well-being Index: 5-item screening (0-25 scale)
• WEMWBS: 14-item comprehensive assessment (14-70 scale)

Quality of Life Instruments:
• WHOQOL-BREF: Physical, psychological, social, environmental domains
• SF-36: 8 domains including physical functioning, mental health

Positive Psychology Measures:
• PERMA Profiler: Positive emotion, Engagement, Relationships, Meaning, Accomplishment
• Flourishing Scale: 8-item measure of social-psychological prosperity

Clinical Applications:
• Chronic disease management with well-being goals
• Preventive care enhancement
• Physician well-being monitoring"""

        # Positive Health Interventions
        slide3 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        title_shape = slide3.shapes.title
        title_shape.text = "Positive Health Interventions"

        content = slide3.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Individual-Level Interventions:
• Three Good Things: Daily gratitude journaling
• Strengths Use: Identifying and applying character strengths
• Savoring: Mindful appreciation of positive experiences
• Acts of Kindness: Planned altruistic behaviors

Clinical Applications:
• Diabetes: Integrating well-being with glycemic control
• Cardiovascular Disease: Stress reduction alongside medical therapy
• Mental Health: Positive psychology as adjunct to psychotherapy

Physician Well-being:
• Self-care strategies for sustainable practice
• Work-life balance and peer support
• Mindfulness training and burnout prevention

Evidence Base:
• Meta-analyses show moderate effect sizes (d=0.34-0.61)
• Improved treatment adherence and quality of life
• Cost-effectiveness in preventive approach"""

        slides.extend([slide1, slide2, slide3])
        return slides

    def add_modern_determinants(self):
        """Add modern determinants integration slides"""
        slides = []

        # Digital Health Determinants
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        title_shape = slide1.shapes.title
        title_shape.text = "Digital Health Determinants"

        content = slide1.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Digital technologies both enable and exacerbate health disparities.

Digital Divide:
• Access barriers: Internet connectivity, device ownership
• Health information: Online resources and telemedicine
• Digital therapeutics: Mobile apps, wearables, AI diagnostics

Social Media Impact:
• Positive: Support networks, health education, peer support
• Negative: Cyberbullying, body image issues, sleep disruption
• Mental Health: Associated with depression (OR=1.48) and anxiety (OR=1.91)

Clinical Applications:
• Digital health history assessment
• Telemedicine integration
• Digital therapeutics prescription
• Media literacy education"""

        # Climate Change and Environmental Health
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        title_shape = slide2.shapes.title
        title_shape.text = "Climate Change and Environmental Health"

        content = slide2.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Climate change affects health through multiple pathways.

Direct Effects:
• Heat-related illness: Dehydration, heatstroke
• Extreme weather: Injuries from floods, cyclones
• Air quality: Respiratory diseases from wildfires
• Vector-borne diseases: Changing mosquito habitats

Indirect Effects:
• Food security: Crop failures, nutritional status
• Water-borne diseases: Contaminated sources
• Mental health: Climate anxiety, displacement trauma

Indian Context:
• Heatwaves: Andhra Pradesh 2015 (2,300 deaths)
• Air pollution: Delhi affects 30 million people
• Cyclone impact: Odisha and Andhra Pradesh vulnerability

Clinical Interventions:
• Climate-sensitive diagnoses
• Environmental vulnerability assessment
• Preventive counseling for heat safety"""

        # Urbanization and Globalization
        slide3 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        title_shape = slide3.shapes.title
        title_shape.text = "Urbanization and Globalization"

        content = slide3.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Urbanization transforms health determinants.

Urban Health Challenges:
• Air pollution and sedentary lifestyles
• Social isolation in high-rise living
• Unhealthy food environments
• Traffic and noise pollution

Urban Advantages:
• Better healthcare access and specialists
• Health education programs
• Emergency services accessibility

Globalization Impacts:
• Migration and refugee health
• Global trade affecting nutrition
• International travel and disease spread
• Vaccine equity disparities

Clinical Applications:
• Cultural competence for diverse populations
• Travel medicine and vaccinations
• Global health ethics
• Urban planning advocacy"""

        # Integration Framework
        slide4 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        title_shape = slide4.shapes.title
        title_shape.text = "Modern Determinants Integration"

        content = slide4.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Comprehensive Modern Health Assessment:

Digital Health Assessment:
• Technology access and preferences
• Social media use patterns
• Online health information seeking

Environmental Vulnerability:
• Climate change exposure risks
• Built environment quality
• Access to green spaces

Global Health Considerations:
• Migration history and cultural background
• International travel patterns
• Global health system experiences

Case Study: Urban Young Professional
• Digital: Heavy screen time, social media anxiety
• Environmental: Air pollution, limited green space
• Urbanization: Sedentary job, fast food consumption
• Globalization: International travel, diverse cultures

Integrated Intervention Plan:
• Digital wellness: Screen time limits, mindfulness apps
• Environmental: Air purifiers, nature exposure
• Lifestyle: Gym membership, healthy meal planning
• Social: Professional networking, hobby groups"""

        slides.extend([slide1, slide2, slide3, slide4])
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
             ["Job satisfaction", "Work-life balance", "Workplace safety", "Career development",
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

    def add_visualization_placeholders(self):
        """Add placeholders for visualizations"""
        viz_slides = []

        visualizations = [
            ("Health Metrics Pyramid", "Base: Basic indicators, Middle: Morbidity measures, Top: Positive health outcomes"),
            ("Park's Five Pillars", "Hereditary, Environmental, Nutritional, Lifestyle, Health Services"),
            ("Flourishing Health Spectrum", "Languishing → Moderate → Flourishing (PERMA framework)"),
            ("21st Century Health Web", "Digital, Climate, Urbanization, Globalization interconnections")
        ]

        for title, description in visualizations:
            slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
            shapes = slide.shapes
            title_shape = shapes.title
            title_shape.text = title

            content = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
            tf = content.text_frame
            tf.text = f"[Visualization Placeholder]\n\n{description}\n\n[Insert diagram/chart here]"

            viz_slides.append(slide)

        return viz_slides

    def add_case_study_and_quiz(self):
        """Add case study and quiz slides"""
        slides = []

        # Case study
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide1.shapes
        title_shape = shapes.title
        title_shape.text = "Clinical Case Study: Mrs. Sharma"

        patient_info = slide1.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(2))
        tf = patient_info.text_frame
        tf.text = "Patient Profile:\n• 52-year-old teacher\n• Presenting: Fatigue and headaches (3 months)\n• Medical History: Hypertension, mild anemia\n• Social: Divorced, single mother\n• Occupational: High school teacher (heavy workload)"

        dimensions_box = slide1.shapes.add_textbox(Inches(1), Inches(4), Inches(8), Inches(3))
        dim_tf = dimensions_box.text_frame
        dim_tf.text = "Affected Health Dimensions:\n\n• Physical: Hypertension, anemia, fatigue\n• Mental: Concentration difficulties\n• Emotional: Overwhelmed, stressed\n• Social: Limited support network\n• Occupational: Work-life imbalance\n• Environmental: Urban pollution, noise"

        # Quiz slide
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide2.shapes
        title_shape = shapes.title
        title_shape.text = "Interactive Knowledge Quiz"

        question_box = slide2.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(1))
        q_tf = question_box.text_frame
        q_tf.text = "Question: Which dimension focuses on cognitive abilities and mental clarity?"
        q_tf.paragraphs[0].font.size = Pt(24)
        q_tf.paragraphs[0].font.bold = True

        options = ["Physical - Body functioning", "Mental - Cognitive abilities", "Emotional - Feelings regulation", "Social - Relationships"]
        for i, option in enumerate(options):
            opt_box = slide2.shapes.add_textbox(Inches(1.5), Inches(3.5 + i * 0.8), Inches(7), Inches(0.6))
            opt_tf = opt_box.text_frame
            opt_tf.text = f"{chr(65 + i)}. {option}"  # A, B, C, D
            opt_tf.paragraphs[0].font.size = Pt(20)

        slides.extend([slide1, slide2])
        return slides

    def add_assessment_questions(self):
        """Add assessment questions slide"""
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide.shapes
        title_shape = shapes.title
        title_shape.text = "Assessment Questions"

        content = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Epidemiological Indicators:
1. Calculate CDR for a population of 250,000 with 3,500 deaths annually.
2. Why is IMR a sensitive indicator of healthcare quality?

Health Determinants:
3. How do Park's five categories interact in coronary heart disease?
4. Describe environmental factors in Indian diarrheal diseases.

Well-being & Positive Health:
5. How to assess well-being using PERMA framework?
6. Positive psychology interventions for treatment-resistant depression?

Modern Determinants:
7. How does climate change impact vector-borne diseases in India?
8. Digital health interventions for social media addiction?

Clinical Integration:
9. How to conduct multidimensional health assessment?
10. Case study: Mrs. Sharma's comprehensive treatment plan."""

        return slide

    def add_summary_and_contact(self):
        """Add summary and contact slides"""
        slides = []

        # Summary slide
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide1.shapes
        title_shape = shapes.title
        title_shape.text = "Module Summary & Key Takeaways"

        summary_points = [
            "Health is multidimensional with eight interconnected dimensions",
            "All dimensions interact and influence each other",
            "Holistic medical practice treats the whole person",
            "Multiple assessment methods provide comprehensive evaluation",
            "Cultural context shapes health perceptions and practices",
            "Epidemiological indicators guide population health strategies",
            "Health determinants framework explains disease causation",
            "Well-being and positive health enhance clinical outcomes",
            "Modern determinants require updated assessment approaches"
        ]

        left = Inches(1)
        top = Inches(2)
        width = Inches(8)
        height = Inches(0.5)

        for i, point in enumerate(summary_points):
            txBox = slide1.shapes.add_textbox(left, top + i * Inches(0.7), width, height)
            tf = txBox.text_frame
            tf.text = f"• {point}"
            tf.paragraphs[0].font.size = Pt(18)

        # Contact slide
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        shapes = slide2.shapes
        title_shape = shapes.title
        title_shape.text = "Contact Information & Resources"

        contact_box = slide2.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(3))
        contact_tf = contact_box.text_frame
        contact_tf.text = """Created by: Dr Siddalingaiah H S
Position: Professor, Community Medicine
Institution: SIMSRH, Tumkur
Email: hssling@yahoo.com
Phone: 8941087719

Resources:
• Park K. Textbook of Preventive and Social Medicine. 26th ed.
• WHO Health Systems Framework
• PERMA Theory of Well-being

Questions? Feedback? Suggestions?
We're here to help you learn!"""

        contact_tf.paragraphs[0].font.size = Pt(18)

        slides.extend([slide1, slide2])
        return slides

    def create_presentation(self):
        """Create the complete enhanced presentation"""
        print("Creating Enhanced Comprehensive Health and Disease Presentation...")

        # Add slides in logical order
        self.add_title_slide()
        self.add_learning_objectives()

        # Core concepts
        health_slides = self.add_health_disease_concepts()

        # Enhanced content sections
        epi_slides = self.add_epidemiological_indicators()
        det_slides = self.add_health_determinants()
        wellbeing_slides = self.add_wellbeing_positive_health()
        modern_slides = self.add_modern_determinants()

        # Dimensions and visualizations
        dimensions_slides = self.add_health_dimensions_detailed()
        viz_slides = self.add_visualization_placeholders()

        # Interactive elements
        case_quiz_slides = self.add_case_study_and_quiz()
        self.add_assessment_questions()

        # Summary and contact
        summary_contact = self.add_summary_and_contact()

        # Save the presentation with timestamp to avoid conflicts
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"Enhanced_Comprehensive_Health_Disease_Presentation_{timestamp}.pptx"
        self.prs.save(output_file)

        total_slides = len(self.prs.slides)
        print(f"✓ Enhanced presentation created successfully: {output_file}")
        print(f"✓ Total slides: {total_slides}")

        print("\nPresentation Structure:")
        print("• Title & Objectives: 2 slides")
        print("• Health & Disease Concepts: 2 slides")
        print("• Epidemiological Indicators: 3 slides")
        print("• Health Determinants: 4 slides")
        print("• Well-being & Positive Health: 3 slides")
        print("• Modern Determinants: 4 slides")
        print("• Health Dimensions (8): 8 slides")
        print("• Visualizations: 4 slides")
        print("• Case Study & Quiz: 2 slides")
        print("• Assessment Questions: 1 slide")
        print("• Summary & Contact: 2 slides")

        return output_file

def main():
    """Main function"""
    try:
        pptx_creator = EnhancedHealthPPTX()
        output_file = pptx_creator.create_presentation()
        print(f"\n🎉 Enhanced presentation created: {output_file}")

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
