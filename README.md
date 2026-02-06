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


## Diagramme Gantt

gantt
    title Kaoz – Planning V1 vers commercialisation
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Fondations (tech)
    Stabilisation audio (STT/TTS, erreurs, edge cases)     :done,    a1, 2026-02-06, 3d
    Sécurité & URLs signées (MinIO, accès)                  :done,    a2, 2026-02-06, 2d

    section Expérience Entretien
    Enchaînement Q1 → Qn automatique                        :active,  b1, 2026-02-08, 4d
    Personnalités recruteur (RH, Manager)                   :         b2, 2026-02-12, 3d
    Mode stress (timer strict, coupure)                     :         b3, 2026-02-15, 2d

    section Feedback & Valeur
    Feedback final structuré (forces/faiblesses/conseils)   :         c1, 2026-02-17, 4d
    Génération audio du feedback                            :         c2, 2026-02-21, 2d

    section Front & UX
    Timer visuel + progression entretien                    :         d1, 2026-02-23, 2d
    UX audio (waveform, états loading propres)              :         d2, 2026-02-25, 3d

    section SaaS minimal
    Création session via UI (CV + offre)                    :         e1, 2026-02-28, 3d
    Comptes utilisateurs (auth simple)                      :         e2, 2026-03-03, 3d
    Limites d’usage (sessions/mois)                         :         e3, 2026-03-06, 2d

    section Beta fermée
    Préparation beta (logs, monitoring léger)               :         f1, 2026-03-08, 2d
    Lancement beta fermée (20–50 users)                     :milestone,f2, 2026-03-10, 0d
    Collecte feedback & ajustements                         :         f3, 2026-03-10, 7d

    section Lancement V1
    Page pricing + onboarding                               :         g1, 2026-03-18, 3d
    Corrections finales                                     :         g2, 2026-03-21, 3d
    Lancement public V1                                     :milestone,g3, 2026-03-25, 0d

