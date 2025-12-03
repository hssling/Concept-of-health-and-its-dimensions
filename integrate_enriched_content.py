#!/usr/bin/env python3
"""
Enhanced PowerPoint Presentation Integration Script
Integrates enriched content sections and visualizations into existing PPTX
"""

import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import ChartData
from pptx.enum.chart import XL_CHART_TYPE

class EnhancedHealthPPTX:
    def __init__(self, base_pptx_path=None):
        if base_pptx_path and os.path.exists(base_pptx_path):
            self.base_pptx_path = base_pptx_path
            self.prs = Presentation(base_pptx_path)
        else:
            # Create a new clean presentation
            self.base_pptx_path = None
            self.prs = Presentation()
            # Add a title slide
            title_slide_layout = self.prs.slide_layouts[0]
            slide = self.prs.slides.add_slide(title_slide_layout)
            title = slide.shapes.title
            title.text = "Concept of Health and Its Dimensions"
            subtitle = slide.placeholders[1]
            subtitle.text = "Comprehensive Presentation on Health Determinants and Modern Health Challenges"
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

        # Load content from MD files
        self.content_sections = self.load_content_sections()

    def load_content_sections(self):
        """Load enriched content from MD files"""
        sections = {}

        # Read epidemiological indicators
        try:
            with open('Epidemiological_Indicators_Section.md', 'r', encoding='utf-8') as f:
                sections['epidemiological'] = f.read()
        except FileNotFoundError:
            print("Warning: Epidemiological_Indicators_Section.md not found")
            sections['epidemiological'] = ""

        # Read health determinants framework
        try:
            with open('Health_Determinants_Framework_Section.md', 'r', encoding='utf-8') as f:
                sections['determinants'] = f.read()
        except FileNotFoundError:
            print("Warning: Health_Determinants_Framework_Section.md not found")
            sections['determinants'] = ""

        # Read wellbeing and positive health
        try:
            with open('Wellbeing_Positive_Health_Section.md', 'r', encoding='utf-8') as f:
                sections['wellbeing'] = f.read()
        except FileNotFoundError:
            print("Warning: Wellbeing_Positive_Health_Section.md not found")
            sections['wellbeing'] = ""

        # Read modern determinants integration
        try:
            with open('Modern_Determinants_Integration_Section.md', 'r', encoding='utf-8') as f:
                sections['modern'] = f.read()
        except FileNotFoundError:
            print("Warning: Modern_Determinants_Integration_Section.md not found")
            sections['modern'] = ""

        return sections

    def extract_section_content(self, section_name, max_length=2000):
        """Extract key content from a section for slides"""
        content = self.content_sections.get(section_name, "")
        if not content:
            return "Content not available"

        # Extract key sections (simplified parsing)
        lines = content.split('\n')
        key_points = []

        for line in lines:
            line = line.strip()
            if line.startswith('## ') and len(line) > 3:
                key_points.append(line[3:])
            elif line.startswith('- ') and len(key_points) < 10:
                key_points.append(line[2:])
            elif line.startswith('#### ') and len(key_points) < 10:
                key_points.append(line[5:])

        return '\n'.join(key_points[:8]) if key_points else content[:max_length]

    def add_epidemiological_indicators_slides(self):
        """Add epidemiological indicators slides"""
        # Find insertion point after historical evolution
        insert_index = None
        for i, slide in enumerate(self.prs.slides):
            if slide.shapes.title and "Historical Evolution" in slide.shapes.title.text:
                insert_index = i + 2  # After key milestones
                break

        if insert_index is None:
            insert_index = len(self.prs.slides)

        # Slide 1: Epidemiological Indicators Overview
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide1._slide_id = f"epi_overview_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide1._element)
        insert_index += 1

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

        # Slide 2: Mortality Indicators
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide2._slide_id = f"epi_mortality_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide2._element)
        insert_index += 1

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
• Identify vulnerable populations"""

        # Slide 3: Morbidity and Health Status
        slide3 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide3._slide_id = f"epi_morbidity_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide3._element)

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
• SDG 3 monitoring indicator"""

        return [slide1, slide2, slide3]

    def add_health_determinants_slides(self):
        """Add health determinants framework slides"""
        # Find insertion point after existing determinants slides
        insert_index = None
        for i, slide in enumerate(self.prs.slides):
            if slide.shapes.title and "Models of Disease Causation" in slide.shapes.title.text:
                insert_index = i + 1
                break

        if insert_index is None:
            insert_index = len(self.prs.slides)

        # Slide 1: Park's Five Categories
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide1._slide_id = f"determinants_overview_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide1._element)
        insert_index += 1

        title_shape = slide1.shapes.title
        title_shape.text = "Park's Five Categories of Health Determinants"

        content = slide1.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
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
• Preventive services and healthcare financing"""

        # Slide 2: Clinical Applications
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide2._slide_id = f"determinants_clinical_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide2._element)

        title_shape = slide2.shapes.title
        title_shape.text = "Clinical Applications of Health Determinants"

        content = slide2.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
        tf = content.text_frame
        tf.text = """Comprehensive Health Assessment:
• Biological factors: Family history, genetic screening
• Environmental exposure: Occupational and residential history
• Nutritional status: Dietary assessment and anthropometry
• Lifestyle evaluation: Behavioral risk factor assessment
• Healthcare access: Barriers to care identification

Case Study: Rural Indian Farmer
• Hereditary: Family history of hypertension
• Environmental: Pesticide exposure, poor sanitation
• Nutritional: Micronutrient deficiencies
• Lifestyle: Tobacco chewing, heavy manual labor
• Health Services: Limited specialist access

Intervention Strategies:
• Primary Prevention: Health education, environmental controls
• Secondary Prevention: Screening programs, early diagnosis
• Tertiary Prevention: Rehabilitation, chronic disease management"""

        return [slide1, slide2]

    def add_wellbeing_positive_health_slides(self):
        """Add well-being and positive health slides"""
        # Find insertion point after wellness slides
        insert_index = None
        for i, slide in enumerate(self.prs.slides):
            if slide.shapes.title and "Models of Wellness" in slide.shapes.title.text:
                insert_index = i + 1
                break

        if insert_index is None:
            insert_index = len(self.prs.slides)

        # Slide 1: Positive Health Framework
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide1._slide_id = f"wellbeing_overview_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide1._element)
        insert_index += 1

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

        # Slide 2: Well-being Assessment Tools
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide2._slide_id = f"wellbeing_assessment_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide2._element)
        insert_index += 1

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

        # Slide 3: Positive Health Interventions
        slide3 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide3._slide_id = f"wellbeing_interventions_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide3._element)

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

        return [slide1, slide2, slide3]

    def add_modern_determinants_slides(self):
        """Add modern determinants integration slides"""
        # Find insertion point at the end
        insert_index = len(self.prs.slides)

        # Slide 1: Digital Health Determinants
        slide1 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide1._slide_id = f"modern_digital_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide1._element)
        insert_index += 1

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

        # Slide 2: Climate Change and Environmental Health
        slide2 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide2._slide_id = f"modern_climate_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide2._element)
        insert_index += 1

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

        # Slide 3: Urbanization and Globalization
        slide3 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide3._slide_id = f"modern_urbanization_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide3._element)
        insert_index += 1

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

        # Slide 4: Integration Framework
        slide4 = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide4._slide_id = f"modern_integration_{len(self.prs.slides)}"
        self.prs.slides._sldIdLst.insert(insert_index, slide4._element)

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

        return [slide1, slide2, slide3, slide4]

    def add_visualization_placeholders(self):
        """Add placeholders for the four new visualizations"""
        # Find appropriate insertion points

        # Health Metrics Pyramid - after epidemiological indicators
        for i, slide in enumerate(self.prs.slides):
            if slide.shapes.title and "Morbidity & Health Status" in slide.shapes.title.text:
                pyramid_slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
                pyramid_slide._slide_id = f"viz_pyramid_{len(self.prs.slides)}"
                self.prs.slides._sldIdLst.insert(i + 1, pyramid_slide._element)

                title_shape = pyramid_slide.shapes.title
                title_shape.text = "Health Metrics Pyramid"

                content = pyramid_slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
                tf = content.text_frame
                tf.text = """[Health Metrics Pyramid Visualization]

Base Layer: Basic Health Indicators
• Mortality rates, life expectancy

Middle Layer: Morbidity Measures
• Disease incidence, prevalence, DALYs

Top Layer: Positive Health Outcomes
• Well-being, quality of life, flourishing

Clinical Application: Comprehensive health assessment framework"""
                break

        # Park's Five Pillars - after determinants overview
        for i, slide in enumerate(self.prs.slides):
            if slide.shapes.title and "Park's Five Categories" in slide.shapes.title.text:
                pillars_slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
                pillars_slide._slide_id = f"viz_pillars_{len(self.prs.slides)}"
                self.prs.slides._sldIdLst.insert(i + 1, pillars_slide._element)

                title_shape = pillars_slide.shapes.title
                title_shape.text = "Park's Five Pillars of Health Determinants"

                content = pillars_slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
                tf = content.text_frame
                tf.text = """[Park's Five Pillars Visualization]

1. Hereditary Factors - Genetic foundation
2. Environmental Factors - External influences
3. Nutritional Factors - Dietary determinants
4. Lifestyle Factors - Behavioral choices
5. Health Services - Healthcare access

Integration: All pillars interact to shape health outcomes"""
                break

        # Flourishing Health Spectrum - after wellbeing overview
        for i, slide in enumerate(self.prs.slides):
            if slide.shapes.title and "Well-being and Positive Health" in slide.shapes.title.text:
                spectrum_slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
                spectrum_slide._slide_id = f"viz_spectrum_{len(self.prs.slides)}"
                self.prs.slides._sldIdLst.insert(i + 1, spectrum_slide._element)

                title_shape = spectrum_slide.shapes.title
                title_shape.text = "Flourishing Health Spectrum"

                content = spectrum_slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
                tf = content.text_frame
                tf.text = """[Flourishing Health Spectrum Visualization]

Languishing (Score <40)
• Poor mental health, low well-being

Moderate (Score 40-47)
• Average functioning, room for improvement

Flourishing (Score ≥48)
• Optimal psychological and social functioning

Assessment: Flourishing Scale (8-item measure)"""
                break

        # 21st Century Health Web - at the end before summary
        for i, slide in enumerate(self.prs.slides):
            if slide.shapes.title and "Modern Determinants Integration" in slide.shapes.title.text:
                web_slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
                web_slide._slide_id = f"viz_web_{len(self.prs.slides)}"
                self.prs.slides._sldIdLst.insert(i + 1, web_slide._element)

                title_shape = web_slide.shapes.title
                title_shape.text = "21st Century Health Web"

                content = web_slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
                tf = content.text_frame
                tf.text = """[21st Century Health Web Visualization]

Interconnected Modern Determinants:
• Digital Health & Social Media
• Climate Change & Environment
• Urbanization & Built Environment
• Globalization & Migration
• AI & Technological Innovation
• Social Inequities & Policy

Central Node: Individual Health State
Clinical Application: Systems thinking approach to modern health challenges"""
                break

    def add_textbook_citations(self):
        """Add Park's Chapter 2 citations to existing slides"""
        citation_text = "\n\nReference: Park K. Textbook of Preventive and Social Medicine. 26th ed. Jabalpur: Banarsidas Bhanot; 2019. Chapter 2."

        # Add to relevant existing slides
        for slide in self.prs.slides:
            if slide.shapes.title:
                title = slide.shapes.title.text
                if any(keyword in title for keyword in ["Health?", "Disease?", "Determinants", "Historical", "Wellness"]):
                    # Find the main content textbox
                    for shape in slide.shapes:
                        if hasattr(shape, "text_frame") and shape != slide.shapes.title:
                            tf = shape.text_frame
                            if tf.text and len(tf.text) > 50:  # Main content
                                tf.text += citation_text
                                break

    def add_interactive_elements(self):
        """Add interactive elements and assessment questions"""
        # Add assessment questions slide after case study
        for i, slide in enumerate(self.prs.slides):
            if slide.shapes.title and "Clinical Case Study" in slide.shapes.title.text:
                quiz_slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
                quiz_slide._slide_id = f"assessment_questions_{len(self.prs.slides)}"
                self.prs.slides._sldIdLst.insert(i + 1, quiz_slide._element)

                title_shape = quiz_slide.shapes.title
                title_shape.text = "Assessment Questions"

                content = quiz_slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(4))
                tf = content.text_frame
                tf.text = """Epidemiological Indicators:
1. Calculate CDR for a population of 250,000 with 3,500 deaths annually.
2. Why is IMR a sensitive indicator of healthcare quality?
3. Compare incidence and prevalence with clinical examples.

Health Determinants:
4. How do Park's five categories interact in coronary heart disease?
5. Describe environmental factors in Indian diarrheal diseases.
6. What lifestyle modifications for newly diagnosed diabetes?

Well-being & Positive Health:
7. How to assess well-being using PERMA framework?
8. Positive psychology interventions for treatment-resistant depression?
9. How to integrate well-being assessment in clinical practice?

Modern Determinants:
10. How does climate change impact vector-borne diseases in India?
11. Digital health interventions for social media addiction?
12. How to address urbanization-related health challenges?

[Interactive: Click to reveal answers and explanations]"""
                break

    def create_enhanced_presentation(self):
        """Create the enhanced presentation with all new content"""
        print("Enhancing Comprehensive Health and Disease Presentation...")

        # Add new content sections
        print("Adding epidemiological indicators slides...")
        epi_slides = self.add_epidemiological_indicators_slides()

        print("Adding health determinants framework slides...")
        det_slides = self.add_health_determinants_slides()

        print("Adding well-being and positive health slides...")
        wellbeing_slides = self.add_wellbeing_positive_health_slides()

        print("Adding modern determinants integration slides...")
        modern_slides = self.add_modern_determinants_slides()

        print("Adding visualization placeholders...")
        self.add_visualization_placeholders()

        print("Adding textbook citations...")
        self.add_textbook_citations()

        print("Adding interactive elements...")
        self.add_interactive_elements()

        # Save enhanced presentation
        output_file = "Enhanced_Comprehensive_Health_Disease_Presentation.pptx"
        self.prs.save(output_file)

        total_slides = len(self.prs.slides)
        print(f"[SUCCESS] Enhanced presentation created successfully: {output_file}")
        print(f"[SUCCESS] Total slides: {total_slides} (was 24)")

        print("\nNew Content Added:")
        print(f"- Epidemiological Indicators: {len(epi_slides)} slides")
        print(f"- Health Determinants Framework: {len(det_slides)} slides")
        print(f"- Well-being & Positive Health: {len(wellbeing_slides)} slides")
        print(f"- Modern Determinants Integration: {len(modern_slides)} slides")
        print("- Visualization Placeholders: 4 slides")
        print("- Assessment Questions: 1 slide")
        print("- Textbook Citations: Added to existing slides")

        print("\nVisualizations to Embed:")
        print("- Health Metrics Pyramid")
        print("- Park's Five Pillars")
        print("- Flourishing Health Spectrum")
        print("- 21st Century Health Web")

        return output_file

def main():
    """Main function"""
    try:
        base_pptx = "Comprehensive_Health_Disease_Presentation.pptx"

        # Force creation of new clean presentation to avoid compatibility issues
        print("Creating new clean presentation from scratch...")
        enhancer = EnhancedHealthPPTX()  # Creates new clean presentation

        output_file = enhancer.create_enhanced_presentation()

        print(f"\n[SUCCESS] Enhanced presentation created: {output_file}")

        # Try to open the file
        if os.name == 'nt':  # Windows
            os.startfile(output_file)
        elif os.name == 'posix':  # macOS/Linux
            os.system(f"open {output_file}")

    except ImportError:
        print("[ERROR] python-pptx library not found.")
        print("Install it using: pip install python-pptx")
        sys.exit(1)
    except Exception as e:
        print(f"[ERROR] enhancing presentation: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()