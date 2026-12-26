import json

import pytest

from chatbot import ChatBot
from text_processor import clean_text, extract_name, normalize_persian


def test_normalize_persian_letters():
    assert normalize_persian("سلام عربي كي") == "سلام عربی کی"


def test_clean_text_normalizes_and_collapses_whitespace():
    assert clean_text("  سَلام!!!   چطووووری؟ ") == "سَلام چطوری"


@pytest.mark.parametrize(
    ("message", "expected"),
    [
        ("اسم من علی است", "علی"),
        ("اسمم سارا", "سارا"),
        ("من رضا هستم", "رضا"),
    ],
)
def test_extract_name(message, expected):
    assert extract_name(message) == expected


def make_bot(tmp_path):
    intents_path = tmp_path / "intents.json"
    log_path = tmp_path / "conversation.log"
    intents_path.write_text(
        json.dumps(
            {
                "intents": [
                    {
                        "tag": "greeting",
                        "patterns": ["سلام"],
                        "responses": ["درود"],
                    },
                    {
                        "tag": "unclear",
                        "patterns": [],
                        "responses": ["متوجه نشدم"],
                    },
                ]
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    return ChatBot(intents_file=str(intents_path), log_file=str(log_path)), log_path


def test_chatbot_matches_intent_and_logs_turn(tmp_path):
    bot, log_path = make_bot(tmp_path)

    assert bot.best_response("سلام") == "درود"
    assert bot.message_count == 1
    assert len(bot.conversation_history) == 1
    assert log_path.exists()
    assert "سلام" in log_path.read_text(encoding="utf-8")


def test_chatbot_falls_back_to_unclear_intent(tmp_path):
    bot, _ = make_bot(tmp_path)

    assert bot.best_response("این جمله در الگوها نیست") == "متوجه نشدم"


def test_invalid_intents_file_raises_value_error(tmp_path):
    invalid_file = tmp_path / "invalid.json"
    invalid_file.write_text("{invalid json", encoding="utf-8")

    with pytest.raises(ValueError, match="معتبر نیست"):
        ChatBot(intents_file=str(invalid_file), log_file=str(tmp_path / "log.txt"))
