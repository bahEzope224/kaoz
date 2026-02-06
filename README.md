stateDiagram-v2
    [*] --> CREATED

    CREATED --> BRIEFING : start_session
    BRIEFING --> QUESTION_ASKED : briefing_audio_played

    QUESTION_ASKED --> ANSWER_RECORDING : user_clicks_record
    ANSWER_RECORDING --> ANALYZING : audio_uploaded

    ANALYZING --> FOLLOW_UP : decision = follow_up
    ANALYZING --> NEXT_QUESTION : decision = next_question
    ANALYZING --> FINISHED : decision = end_interview

    FOLLOW_UP --> ANSWER_RECORDING : follow_up_audio_played
    NEXT_QUESTION --> QUESTION_ASKED : next_question_ready

    FINISHED --> FEEDBACK : generate_feedback
    FEEDBACK --> [*]

    
| État             | Responsabilité                  |
| ---------------- | ------------------------------- |
| CREATED          | session créée, données stockées |
| BRIEFING         | immersion + règles              |
| QUESTION_ASKED   | IA parle                        |
| ANSWER_RECORDING | user parle                      |
| ANALYZING        | STT + LLM                       |
| FOLLOW_UP        | correction / relance            |
| NEXT_QUESTION    | progression                     |
| FINISHED         | clôture                         |
| FEEDBACK         | valeur principale               |
