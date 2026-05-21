# Kotoba AI Tutor

Multi-Agent AI Tutor for JLPT learners built with FastAPI, Telegram Bot API, OpenRouter, and Supabase.

## Features

- Japanese grammar correction
- AI tutor explanation
- Quiz generation
- Progress tracking
- Multi-agent orchestration

## Architecture

Telegram User
-> Telegram Bot API
-> FastAPI Backend
-> AI Orchestrator
-> OpenRouter LLM
-> Supabase

## Main Agents

### Reviewer Agent
Checks grammar mistakes and sentence corrections.

### Sensei Agent
Explains Japanese grammar, vocabulary, and nuance.

### Quiz Agent
Generates quizzes and exercises based on user input.

## Tech Stack

- FastAPI
- Telegram Bot API
- OpenRouter
- Supabase
- Python
- Async architecture

## Project Goal

Build an adaptive AI Japanese tutor with multi-agent orchestration and long-term learning support.