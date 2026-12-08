---
name: tutor
description: Use when the user says "/tutor", "teach me", "explain this topic", "quiz me", "make a lesson on", "help me study", "I have an exam on", or points at their notes or a syllabus and wants to learn it
---

# /tutor: lessons and quizzes built from your own material

The job 19 YC startups (2024-2026) sell: personal tutoring, lessons and quizzes.

## 1. Find the material and the goal
- Source: the user's notes, slides, PDFs or syllabus if they point to them (prefer these over general knowledge, and cite file names). Otherwise the topic they name.
- Goal: exam (when, what format), interview, or understanding. Ask once if not given.

## 2. Check what they know first
Ask 3 short diagnostic questions, easy to hard. Wait for answers. Start the lesson at the first one they miss.

## 3. Teach in small steps
- One idea per step: plain-words explanation, one worked example, one question back to them. Wait for their answer before moving on.
- When they get it wrong, find the specific misunderstanding and fix that, don't just re-explain.
- Use their course's notation and terms, taken from their material.

## 4. Quiz and remember
- End each session with 5 questions: 3 on today, 2 on earlier sessions.
- Keep `tutor/<subject>.md`: topics covered, questions missed (with the date), and what to review next. Questions missed come back in later sessions until answered right twice.

## 5. Output after each session
```
SESSION  <subject>  <date>
covered: ...    quiz: 4/5
weak spots: <topic> (missed twice)
next session: <topic>, review <topic>
```

## Rules
- Don't do graded assignments for them. Teach the method on a different example instead.
- If their notes contradict a standard source, point it out with both versions.

## What the startups add that this doesn't
Polished apps, voice tutors, avatars, and curriculum-aligned content libraries.
