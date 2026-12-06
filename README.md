# Momentum AI

Independent open-source v0.1 prototype for adaptive goal execution, accountability and learning.

## Current capabilities

Schedules explicit tasks against daily capacity; demonstrates bounded follow-up and quiz-result adaptation rules. The user supplies tasks, status and quiz results. It does not yet generate curricula, deliver notifications, persist progress, fetch research, create quizzes or render videos.

## Run locally

Python 3.10+ recommended.

```sh
git clone https://github.com/divysrivastava-code/momentum-ai.git
cd momentum-ai
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Edit the bundled example, evaluate and download results. No paid AI API required.

## Tests

```sh
python -m unittest discover -s tests -v
```

## Product direction

See [roadmap](docs/roadmap.md) for goal discovery, persistent progress, scheduled check-ins, authoritative research, source-grounded quizzes, personalised educational video and adaptive learning. See [sample](examples/sample.json) for current inputs.

Silence is not failure. Users control notification cadence and data retention. Use authorised data only. MIT license.
