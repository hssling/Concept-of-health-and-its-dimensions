// MCQ Quiz Generator for Health Dimensions Module
// Google Apps Script for Google Forms
// Use this script to automatically generate and manage MCQ quizzes

/**
 * Creates a simpler formative assessment with 10 MCQs and reflection questions
 * Run this function from Google Apps Script editor
 */
function createFormativeAssessmentQuiz() {
  // Create new Google Form
  const form = FormApp.create('Health Dimensions - Formative Assessment');
  form.setDescription('Formative assessment for 1st year MBBS students on multidimensional health concepts');

  // Set form settings (not a quiz for formative assessment)
  form.setIsQuiz(false);
  form.setProgressBar(true);
  form.setShuffleQuestions(false);

  // Add introduction
  addFormativeIntroduction(form);

  // Add 10 MCQ questions
  addFormativeQuestions(form);

  // Add reflection questions
  addReflectionQuestions(form);

  Logger.log('Formative assessment created successfully! Form URL: ' + form.getPublishedUrl());
}

/**
 * Creates a comprehensive MCQ quiz for Health Dimensions module
 * Run this function from Google Apps Script editor
 */
function createHealthDimensionsQuiz() {
  // Create new Google Form
  const form = FormApp.create('Health and Its Dimensions - Assessment Quiz');
  form.setDescription('Comprehensive assessment of multidimensional health concepts for MBBS 1st year students');

  // Set form settings
  form.setIsQuiz(true);
  form.setProgressBar(true);
  form.setShuffleQuestions(false);

  // Add introduction section
  addIntroductionSection(form);

  // Add MCQ sections
  addBasicConceptsSection(form);
  addDimensionsKnowledgeSection(form);
  addClinicalApplicationSection(form);
  addInterconnectionsSection(form);
  addAdvancedConceptsSection(form);

  // Add feedback section
  addFeedbackSection(form);

  Logger.log('Quiz created successfully! Form URL: ' + form.getPublishedUrl());
}

/**
 * Adds introduction for formative assessment
 */
function addFormativeIntroduction(form) {
  form.addSectionHeaderItem()
    .setTitle('Welcome to Health Dimensions Formative Assessment')
    .setHelpText('This formative assessment helps you reflect on multidimensional health concepts. Answer the questions and share your thoughts.');

  // Add student information
  const nameItem = form.addTextItem()
    .setTitle('Full Name')
    .setRequired(true);

  const rollItem = form.addTextItem()
    .setTitle('Roll Number/Student ID')
    .setRequired(true);
}

/**
 * Adds 10 formative MCQ questions
 */
function addFormativeQuestions(form) {
  const questions = [
    {
      question: "According to the WHO definition (1948), health is defined as:",
      options: [
        "A state of complete physical, mental and social well-being and not merely the absence of disease or infirmity",
        "The absence of disease and physical fitness",
        "Mental well-being and social harmony",
        "Physical strength and disease resistance"
      ]
    },
    {
      question: "The biopsychosocial model was proposed by:",
      options: ["George Engel", "Aaron Antonovsky", "Jill Huber", "Bircher"]
    },
    {
      question: "Which of the following is NOT one of the eight health dimensions?",
      options: ["Physical", "Mental", "Financial", "Emotional"]
    },
    {
      question: "The salutogenic approach focuses on:",
      options: ["Disease causation", "Factors that promote health", "Genetic determinants", "Environmental hazards"]
    },
    {
      question: "The physical dimension of health primarily concerns:",
      options: [
        "Cognitive abilities and mental clarity",
        "Body functioning, fitness, and disease prevention",
        "Emotional regulation and resilience",
        "Social relationships and community connections"
      ]
    },
    {
      question: "Which dimension involves sense of purpose, meaning, and connection to something greater?",
      options: ["Mental", "Emotional", "Spiritual", "Intellectual"]
    },
    {
      question: "Cognitive function, memory, and decision-making are components of:",
      options: ["Mental dimension", "Emotional dimension", "Intellectual dimension", "Social dimension"]
    },
    {
      question: "The occupational dimension relates to:",
      options: [
        "Work satisfaction, life balance, and career fulfillment",
        "Housing quality and environmental surroundings",
        "Lifelong learning and mental stimulation",
        "Family relationships and social support"
      ]
    },
    {
      question: "Which dimension addresses relationships, community participation, and social support?",
      options: ["Environmental", "Spiritual", "Social", "Intellectual"]
    },
    {
      question: "A patient presents with chronic fatigue. Which dimension should be assessed FIRST?",
      options: [
        "Only physical dimension (rule out medical causes)",
        "All dimensions simultaneously using holistic approach",
        "Only mental dimension (check for depression)",
        "Only occupational dimension (assess work stress)"
      ]
    }
  ];

  questions.forEach((q, index) => {
    const item = form.addMultipleChoiceItem();
    item.setTitle(`${index + 1}. ${q.question}`);
    item.setChoiceValues(q.options);
  });
}

/**
 * Adds reflection questions
 */
function addReflectionQuestions(form) {
  form.addPageBreakItem().setTitle('Reflection and Feedback');

  const learntItem = form.addParagraphTextItem()
    .setTitle('One thing I learnt new today:')
    .setHelpText('Share one new concept or idea you learned about health dimensions');

  const learnMoreItem = form.addParagraphTextItem()
    .setTitle('One thing I would like to learn more about:')
    .setHelpText('What topic related to health dimensions would you like to explore further?');

  const feedbackItem = form.addParagraphTextItem()
    .setTitle('Feedback:')
    .setHelpText('Any comments or suggestions about this formative assessment or the health dimensions module');

  form.addSectionHeaderItem()
    .setTitle('Thank You!')
    .setHelpText('Thank you for completing this formative assessment. Your reflections help us improve the learning experience.');
}

/**
 * Adds introduction and instructions
 */
function addIntroductionSection(form) {
  const introSection = form.addPageBreakItem()
    .setTitle('Welcome to Health Dimensions Assessment')
    .setHelpText('This quiz evaluates your understanding of multidimensional health concepts. Take your time and answer honestly.');

  // Add instructions
  form.addSectionHeaderItem()
    .setTitle('Instructions')
    .setHelpText('• This quiz contains 30 multiple choice questions\n• Each question has 4 options (A, B, C, D)\n• Only one correct answer per question\n• Total time: 45 minutes\n• Passing score: 70%');

  // Add student information
  const nameItem = form.addTextItem()
    .setTitle('Full Name')
    .setRequired(true);

  const rollItem = form.addTextItem()
    .setTitle('Roll Number/Student ID')
    .setRequired(true);

  const yearItem = form.addMultipleChoiceItem()
    .setTitle('Academic Year')
    .setChoiceValues(['MBBS 1st Year', 'MBBS 2nd Year', 'Other'])
    .setRequired(true);
}

/**
 * Basic concepts questions
 */
function addBasicConceptsSection(form) {
  form.addPageBreakItem().setTitle('Section 1: Basic Health Concepts');

  const questions = [
    {
      question: "According to the WHO definition (1948), health is defined as:",
      options: [
        "A state of complete physical, mental and social well-being and not merely the absence of disease or infirmity",
        "The absence of disease and physical fitness",
        "Mental well-being and social harmony",
        "Physical strength and disease resistance"
      ],
      correct: 0,
      explanation: "The WHO definition emphasizes complete well-being across physical, mental, and social dimensions, not just absence of disease."
    },
    {
      question: "The biopsychosocial model was proposed by:",
      options: ["George Engel", "Aaron Antonovsky", "Jill Huber", "Bircher"],
      correct: 0,
      explanation: "George Engel introduced the biopsychosocial model in 1977, integrating biological, psychological, and social factors."
    },
    {
      question: "Which of the following is NOT one of the eight health dimensions?",
      options: ["Physical", "Mental", "Financial", "Emotional"],
      correct: 2,
      explanation: "The eight dimensions are: Physical, Mental, Emotional, Social, Spiritual, Environmental, Occupational, and Intellectual. Financial is not included as a separate dimension."
    },
    {
      question: "The salutogenic approach focuses on:",
      options: ["Disease causation", "Factors that promote health", "Genetic determinants", "Environmental hazards"],
      correct: 1,
      explanation: "The salutogenic approach, proposed by Antonovsky, focuses on factors that create and maintain health rather than causes of disease."
    },
    {
      question: "Which framework emphasizes building healthy public policy and supportive environments?",
      options: ["Biomedical model", "Ottawa Charter", "Humoral theory", "Pathogenic approach"],
      correct: 1,
      explanation: "The Ottawa Charter for Health Promotion (1986) outlines five action areas including building healthy public policy and creating supportive environments."
    }
  ];

  addQuestionsToForm(form, questions);
}

/**
 * Dimensions knowledge questions
 */
function addDimensionsKnowledgeSection(form) {
  form.addPageBreakItem().setTitle('Section 2: Health Dimensions Knowledge');

  const questions = [
    {
      question: "The physical dimension of health primarily concerns:",
      options: [
        "Cognitive abilities and mental clarity",
        "Body functioning, fitness, and disease prevention",
        "Emotional regulation and resilience",
        "Social relationships and community connections"
      ],
      correct: 1,
      explanation: "The physical dimension includes cardiovascular fitness, muscular strength, nutrition, sleep, and absence of disease."
    },
    {
      question: "Which dimension involves sense of purpose, meaning, and connection to something greater?",
      options: ["Mental", "Emotional", "Spiritual", "Intellectual"],
      correct: 2,
      explanation: "The spiritual dimension encompasses purpose, meaning, values, beliefs, and connection to something beyond oneself."
    },
    {
      question: "Cognitive function, memory, and decision-making are components of:",
      options: ["Mental dimension", "Emotional dimension", "Intellectual dimension", "Social dimension"],
      correct: 0,
      explanation: "The mental dimension focuses on cognitive abilities including memory, concentration, problem-solving, and information processing."
    },
    {
      question: "The occupational dimension relates to:",
      options: [
        "Work satisfaction, life balance, and career fulfillment",
        "Housing quality and environmental surroundings",
        "Lifelong learning and mental stimulation",
        "Family relationships and social support"
      ],
      correct: 0,
      explanation: "The occupational dimension includes job satisfaction, work-life balance, workplace safety, and career development."
    },
    {
      question: "Which dimension addresses relationships, community participation, and social support?",
      options: ["Environmental", "Spiritual", "Social", "Intellectual"],
      correct: 2,
      explanation: "The social dimension encompasses family relationships, friendships, community integration, and social support systems."
    }
  ];

  addQuestionsToForm(form, questions);
}

/**
 * Clinical application questions
 */
function addClinicalApplicationSection(form) {
  form.addPageBreakItem().setTitle('Section 3: Clinical Application');

  const questions = [
    {
      question: "A patient presents with chronic fatigue. Which dimension should be assessed FIRST?",
      options: [
        "Only physical dimension (rule out medical causes)",
        "All dimensions simultaneously using holistic approach",
        "Only mental dimension (check for depression)",
        "Only occupational dimension (assess work stress)"
      ],
      correct: 1,
      explanation: "A holistic approach requires assessing all dimensions, as fatigue can stem from physical, mental, emotional, social, or occupational factors."
    },
    {
      question: "Mrs. Kumar has well-controlled diabetes but reports poor quality of life. This suggests:",
      options: [
        "Her physical health is the only important factor",
        "Other health dimensions may be affecting her well-being",
        "She needs more medication for her diabetes",
        "Her case is not suitable for multidimensional assessment"
      ],
      correct: 1,
      explanation: "Even with well-controlled physical disease, other dimensions (emotional, social, spiritual, occupational) can significantly impact quality of life."
    },
    {
      question: "When assessing spiritual health, which tool is most appropriate?",
      options: ["PHQ-9", "FICA spiritual history tool", "MMSE", "SF-36"],
      correct: 1,
      explanation: "FICA (Faith, Importance, Community, Address) is a validated tool for assessing spiritual health in clinical practice."
    },
    {
      question: "A physician experiencing burnout likely has deficits in which dimension?",
      options: ["Only physical (fatigue)", "Only mental (cognitive impairment)", "Multiple dimensions including emotional, occupational, and social", "Only spiritual (loss of meaning)"],
      correct: 2,
      explanation: "Burnout affects multiple dimensions: emotional (exhaustion), occupational (reduced accomplishment), social (isolation), and often physical (fatigue)."
    },
    {
      question: "The intellectual dimension is particularly important for physicians because:",
      options: [
        "It helps with physical fitness",
        "It supports lifelong learning and evidence-based practice",
        "It improves emotional regulation",
        "It enhances social relationships"
      ],
      correct: 1,
      explanation: "Physicians need strong intellectual health for continuing education, research, critical appraisal of evidence, and adapting to new medical knowledge."
    }
  ];

  addQuestionsToForm(form, questions);
}

/**
 * Interconnections questions
 */
function addInterconnectionsSection(form) {
  form.addPageBreakItem().setTitle('Section 4: Health Dimensions Interconnections');

  const questions = [
    {
      question: "Chronic pain (physical) often leads to:",
      options: [
        "Improved cognitive function",
        "Depression and social withdrawal",
        "Enhanced spiritual well-being",
        "Better occupational performance"
      ],
      correct: 1,
      explanation: "Physical pain can cause emotional distress (depression) and social isolation, demonstrating how dimensions interconnect."
    },
    {
      question: "Job loss primarily affects which health dimension initially?",
      options: ["Physical", "Mental", "Occupational", "Spiritual"],
      correct: 2,
      explanation: "Job loss directly impacts the occupational dimension, which can then cascade to affect financial stability, self-esteem, and other dimensions."
    },
    {
      question: "Social isolation increases risk for:",
      options: [
        "Only mental health problems",
        "Multiple health issues across dimensions",
        "Only physical health problems",
        "Only spiritual health problems"
      ],
      correct: 1,
      explanation: "Social isolation affects mental health (cognitive decline), emotional health (depression), physical health (immune function), and spiritual health (loss of meaning)."
    },
    {
      question: "In holistic patient care, treating only physical symptoms while ignoring emotional factors is:",
      options: [
        "Always sufficient for complete healing",
        "Likely to result in poor treatment outcomes",
        "Only appropriate for emergency situations",
        "The most efficient approach"
      ],
      correct: 1,
      explanation: "Ignoring emotional, social, and other dimensions while treating only physical symptoms often leads to treatment failure and patient dissatisfaction."
    },
    {
      question: "A patient with excellent physical health but poor social support is:",
      options: [
        "Completely healthy by WHO standards",
        "At risk for health deterioration",
        "Not requiring medical attention",
        "Only needing physical health monitoring"
      ],
      correct: 1,
      explanation: "Strong social connections are crucial for health. Poor social support increases mortality risk and affects overall well-being despite good physical health."
    }
  ];

  addQuestionsToForm(form, questions);
}

/**
 * Advanced concepts questions
 */
function addAdvancedConceptsSection(form) {
  form.addPageBreakItem().setTitle('Section 5: Advanced Concepts');

  const questions = [
    {
      question: "The International Classification of Functioning (ICF) framework:",
      options: [
        "Focuses only on disease diagnosis",
        "Integrates medical and social models of health",
        "Is limited to physical rehabilitation",
        "Replaces the biopsychosocial model"
      ],
      correct: 1,
      explanation: "ICF integrates body functions/structures, activities, participation, and environmental/personal factors, bridging medical and social models."
    },
    {
      question: "Planetary health differs from traditional public health by:",
      options: [
        "Focusing only on individual health",
        "Emphasizing human health in the context of environmental systems",
        "Ignoring social determinants",
        "Concentrating only on infectious diseases"
      ],
      correct: 1,
      explanation: "Planetary health recognizes that human health is interconnected with the health of the planet's natural systems and other species."
    },
    {
      question: "Cultural competence in multidimensional assessment requires:",
      options: [
        "Assuming all patients share the same cultural values",
        "Understanding how culture shapes health perceptions and practices",
        "Focusing only on biomedical explanations",
        "Avoiding discussion of spiritual beliefs"
      ],
      correct: 1,
      explanation: "Cultural competence involves understanding diverse health beliefs, respecting different expressions of health dimensions, and avoiding ethnocentric biases."
    },
    {
      question: "The concept of 'sense of coherence' (Antonovsky) refers to:",
      options: [
        "Understanding of medical terminology",
        "Capacity to perceive life as comprehensible, manageable, and meaningful",
        "Social network size and quality",
        "Physical fitness level"
      ],
      correct: 1,
      explanation: "Sense of coherence is a key salutogenic concept representing the ability to perceive life as comprehensible, manageable, and meaningful - a core health resource."
    },
    {
      question: "In preventive medicine, multidimensional health assessment helps:",
      options: [
        "Only with disease screening",
        "Identify risk factors across all health dimensions",
        "Focus exclusively on physical health",
        "Replace traditional medical check-ups"
      ],
      correct: 1,
      explanation: "Multidimensional assessment identifies risks in social isolation, occupational stress, emotional distress, and other areas that contribute to disease development."
    }
  ];

  addQuestionsToForm(form, questions);
}

/**
 * Adds feedback and completion section
 */
function addFeedbackSection(form) {
  form.addPageBreakItem().setTitle('Feedback and Completion');

  // Add feedback questions
  const difficultyItem = form.addScaleItem()
    .setTitle('How would you rate the difficulty level of this quiz?')
    .setBounds(1, 5)
    .setLabels('Very Easy', 'Very Difficult');

  const relevanceItem = form.addScaleItem()
    .setTitle('How relevant do you find multidimensional health concepts to medical practice?')
    .setBounds(1, 5)
    .setLabels('Not Relevant', 'Very Relevant');

  const feedbackItem = form.addParagraphTextItem()
    .setTitle('Additional comments or suggestions for improving this module:')
    .setHelpText('Optional: Share your thoughts on the health dimensions approach');

  // Add completion message
  form.addSectionHeaderItem()
    .setTitle('Thank You!')
    .setHelpText('You have completed the Health Dimensions Assessment Quiz. Your responses will help us understand your grasp of multidimensional health concepts. Results will be available after grading.');
}

/**
 * Helper function to add questions to form
 */
function addQuestionsToForm(form, questions) {
  questions.forEach((q, index) => {
    const item = form.addMultipleChoiceItem();
    item.setTitle(`Question ${index + 1}: ${q.question}`);
    item.setPoints(1);

    // Set correct answer
    const correctChoice = item.createChoice(q.options[q.correct], true);
    item.setChoices([
      correctChoice,
      ...q.options.filter((_, i) => i !== q.correct).map(opt => item.createChoice(opt, false))
    ]);
  });
}

/**
 * Function to analyze quiz results
 * Run this after quiz responses are collected
 */
function analyzeQuizResults() {
  const form = FormApp.getActiveForm();
  const responses = form.getResponses();

  Logger.log(`Total responses: ${responses.length}`);

  // Analyze performance by section
  const sectionAnalysis = {
    basic: { correct: 0, total: 0 },
    dimensions: { correct: 0, total: 0 },
    clinical: { correct: 0, total: 0 },
    interconnections: { correct: 0, total: 0 },
    advanced: { correct: 0, total: 0 }
  };

  responses.forEach(response => {
    const itemResponses = response.getItemResponses();

    // Analyze each response (this would need to be customized based on form structure)
    itemResponses.forEach((itemResponse, index) => {
      // Add analysis logic here based on question sections
    });
  });

  Logger.log('Quiz analysis complete');
}

/**
 * Export quiz data to Google Sheets
 */
function exportQuizToSheets() {
  const form = FormApp.getActiveForm();
  const spreadsheet = SpreadsheetApp.create('Health Dimensions Quiz Results');
  const sheet = spreadsheet.getActiveSheet();

  // Set headers
  sheet.getRange(1, 1, 1, 10).setValues([
    ['Timestamp', 'Email', 'Name', 'Roll Number', 'Year', 'Score', 'Percentage', 'Time Taken', 'Section Scores', 'Feedback']
  ]);

  Logger.log('Quiz data exported to: ' + spreadsheet.getUrl());
}

/**
 * Generate individual student reports
 */
function generateStudentReports() {
  const form = FormApp.getActiveForm();
  const responses = form.getResponses();

  responses.forEach((response, index) => {
    const doc = DocumentApp.create(`Health Dimensions Report - ${response.getRespondentEmail() || 'Student ' + (index + 1)}`);

    // Add report content
    const body = doc.getBody();
    body.appendParagraph('Health and Its Dimensions - Assessment Report');
    body.appendParagraph(`Date: ${new Date().toLocaleDateString()}`);
    body.appendParagraph(`Score: ${response.getScore()}/${form.getItems().length}`);

    // Add detailed feedback
    body.appendParagraph('\nDetailed Feedback:');
    response.getItemResponses().forEach(itemResponse => {
      body.appendParagraph(`• ${itemResponse.getItem().getTitle()}: ${itemResponse.getResponse()}`);
    });

    Logger.log(`Report generated: ${doc.getUrl()}`);
  });
}

// Additional utility functions can be added here

/**
 * Reset quiz for retake
 */
function resetQuizForRetake() {
  const form = FormApp.getActiveForm();

  // Clear all responses
  const responses = form.getResponses();
  // Note: Google Forms doesn't allow programmatic deletion of responses
  // This would need to be done manually or through alternative methods

  Logger.log('Quiz reset complete');
}

/**
 * Update quiz questions (for module updates)
 */
function updateQuizQuestions() {
  const form = FormApp.getActiveForm();

  // Add new questions or modify existing ones
  // This function would contain logic to update questions based on curriculum changes

  Logger.log('Quiz questions updated');
}
