#!/usr/bin/env python3
"""
PPTX Validation Script
Validates the enhanced presentation structure and content
"""

import os
import sys
from pptx import Presentation

def validate_presentation(file_path):
    """Validate the PPTX presentation structure and content"""
    validation_report = {
        'file_exists': False,
        'file_opens': False,
        'total_slides': 0,
        'slide_titles': [],
        'new_content_sections': [],
        'visualization_placeholders': [],
        'citations_found': [],
        'issues': []
    }

    # Check if file exists
    if not os.path.exists(file_path):
        validation_report['issues'].append(f"File not found: {file_path}")
        return validation_report

    validation_report['file_exists'] = True

    try:
        prs = Presentation(file_path)
        validation_report['file_opens'] = True

        # Try to get slides safely
        try:
            slides = list(prs.slides)
            validation_report['total_slides'] = len(slides)
        except Exception as e:
            validation_report['issues'].append(f"Error accessing slides: {e}")
            # Try alternative method to count slides
            try:
                validation_report['total_slides'] = len(prs.slides._sldIdLst)
                print(f"Using alternative slide count method: {validation_report['total_slides']} slides")
            except:
                validation_report['total_slides'] = 0
            if validation_report['total_slides'] == 0:
                return validation_report

        # Extract slide titles
        if slides:
            for i, slide in enumerate(slides):
                try:
                    title = slide.shapes.title.text if slide.shapes.title else f"Slide {i+1} (No title)"
                    validation_report['slide_titles'].append(title)
                except Exception as e:
                    validation_report['issues'].append(f"Error reading slide {i+1}: {e}")
                    validation_report['slide_titles'].append(f"Slide {i+1} (Error)")
        else:
            # If slides list is empty, try to access slides differently
            try:
                for i, slide_id in enumerate(prs.slides._sldIdLst):
                    validation_report['slide_titles'].append(f"Slide {i+1} (ID: {slide_id})")
            except:
                validation_report['slide_titles'] = []

    except Exception as e:
        validation_report['issues'].append(f"Error opening presentation: {e}")
        return validation_report

    return validation_report

def validate_content_accuracy():
    """Validate that content from MD files is accurately represented"""
    content_validation = {
        'epidemiological_content': False,
        'determinants_content': False,
        'wellbeing_content': False,
        'modern_content': False,
        'issues': []
    }

    # Check epidemiological indicators content
    try:
        with open('Epidemiological_Indicators_Section.md', 'r', encoding='utf-8') as f:
            epi_content = f.read().lower()
            if 'crude death rate' in epi_content and 'infant mortality rate' in epi_content:
                content_validation['epidemiological_content'] = True
            else:
                content_validation['issues'].append("Epidemiological content may be incomplete")
    except FileNotFoundError:
        content_validation['issues'].append("Epidemiological_Indicators_Section.md not found")

    # Check determinants content
    try:
        with open('Health_Determinants_Framework_Section.md', 'r', encoding='utf-8') as f:
            det_content = f.read().lower()
            if 'park' in det_content and 'five categories' in det_content:
                content_validation['determinants_content'] = True
            else:
                content_validation['issues'].append("Health determinants content may be incomplete")
    except FileNotFoundError:
        content_validation['issues'].append("Health_Determinants_Framework_Section.md not found")

    # Check wellbeing content
    try:
        with open('Wellbeing_Positive_Health_Section.md', 'r', encoding='utf-8') as f:
            wb_content = f.read().lower()
            if 'positive health' in wb_content and 'flourishing' in wb_content:
                content_validation['wellbeing_content'] = True
            else:
                content_validation['issues'].append("Wellbeing content may be incomplete")
    except FileNotFoundError:
        content_validation['issues'].append("Wellbeing_Positive_Health_Section.md not found")

    # Check modern determinants content
    try:
        with open('Modern_Determinants_Integration_Section.md', 'r', encoding='utf-8') as f:
            mod_content = f.read().lower()
            if 'digital health' in mod_content and 'climate change' in mod_content:
                content_validation['modern_content'] = True
            else:
                content_validation['issues'].append("Modern determinants content may be incomplete")
    except FileNotFoundError:
        content_validation['issues'].append("Modern_Determinants_Integration_Section.md not found")

    return content_validation

def generate_validation_report():
    """Generate comprehensive validation report"""
    print("VALIDATION REPORT: Enhanced PPTX Presentation")
    print("=" * 60)

    # Validate presentation structure
    pptx_file = "Enhanced_Comprehensive_Health_Disease_Presentation.pptx"
    report = validate_presentation(pptx_file)

    print(f"File Status: {'EXISTS' if report['file_exists'] else 'MISSING'}")
    print(f"File Opens: {'SUCCESSFULLY' if report['file_opens'] else 'FAILED'}")
    print(f"Total Slides: {report['total_slides']} (Expected: 58)")

    # Check slide count
    if report['total_slides'] != 58:
        report['issues'].append(f"Incorrect slide count: {report['total_slides']} (expected 58)")

    print("\nNew Content Sections Added:")
    expected_sections = [
        "Epidemiological Indicators", "Mortality Indicators", "Morbidity & Health Status Indicators",
        "Park's Five Categories of Health Determinants", "Clinical Applications of Health Determinants",
        "Well-being and Positive Health", "Well-being Assessment Tools", "Positive Health Interventions",
        "Digital Health Determinants", "Climate Change and Environmental Health",
        "Urbanization and Globalization", "Modern Determinants Integration"
    ]

    found_sections = 0
    for section in expected_sections:
        if any(section in title for title in report['slide_titles']):
            print(f"  [OK] {section}")
            found_sections += 1
        else:
            print(f"  [MISSING] {section}")
            report['issues'].append(f"Missing section: {section}")

    print(f"\nContent Sections: {found_sections}/{len(expected_sections)} found")

    print("\nVisualization Placeholders:")
    expected_viz = [
        "Health Metrics Pyramid", "Park's Five Pillars",
        "Flourishing Health Spectrum", "21st Century Health Web"
    ]

    found_viz = 0
    for viz in expected_viz:
        if any(viz in title for title in report['slide_titles']):
            print(f"  [OK] {viz}")
            found_viz += 1
        else:
            print(f"  [MISSING] {viz}")
            report['issues'].append(f"Missing visualization: {viz}")

    print(f"\nVisualizations: {found_viz}/{len(expected_viz)} found")

    print("\nTextbook Citations:")
    if report['citations_found']:
        for citation in report['citations_found']:
            print(f"  [OK] {citation}")
        print(f"Citations: {len(report['citations_found'])} slides with references")
    else:
        print("  [MISSING] No citations found")
        report['issues'].append("No textbook citations found in slides")

    # Validate content accuracy
    print("\nContent Accuracy Check:")
    content_check = validate_content_accuracy()

    checks = [
        ("Epidemiological Indicators", content_check['epidemiological_content']),
        ("Health Determinants", content_check['determinants_content']),
        ("Well-being & Positive Health", content_check['wellbeing_content']),
        ("Modern Determinants", content_check['modern_content'])
    ]

    for name, status in checks:
        print(f"  [{'OK' if status else 'ISSUE'}] {name} content validation")

    if content_check['issues']:
        for issue in content_check['issues']:
            report['issues'].append(issue)

    # Check for assessment questions
    assessment_found = any("Assessment Questions" in title for title in report['slide_titles'])
    print(f"\nAssessment Questions: {'Found' if assessment_found else 'Missing'}")
    if not assessment_found:
        report['issues'].append("Assessment Questions slide not found")

    # Overall status
    print("\nOVERALL VALIDATION STATUS:")
    if not report['issues']:
        print("ALL CHECKS PASSED - Presentation is fully validated!")
    else:
        print("ISSUES FOUND - Review required")
        print("\nIssues to Address:")
        for i, issue in enumerate(report['issues'], 1):
            print(f"  {i}. {issue}")

    # Recommendations
    print("\nRECOMMENDATIONS:")
    if report['issues']:
        print("- Fix identified issues before final deployment")
        print("- Test slide transitions and animations")
        print("- Verify design consistency across all slides")
        print("- Check content formatting and readability")
    else:
        print("- Test presentation in different PowerPoint versions")
        print("- Verify animations and transitions work correctly")
        print("- Check presentation on different screen resolutions")
        print("- Validate accessibility features")

    return report

if __name__ == "__main__":
    generate_validation_report()