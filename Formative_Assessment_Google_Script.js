// Formative Assessment Generator for Health Dimensions Module
// Google Apps Script for Google Forms
// Use this script to create a formative assessment with MCQs and reflection questions

/**
 * Creates a formative assessment with 10 MCQs and reflection questions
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
