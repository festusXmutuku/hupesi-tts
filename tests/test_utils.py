import numpy as np
import pytest
from vieneu.utils import _linear_overlap_add, extract_speech_ids
from vieneu_utils.core_utils import (
    split_text_into_chunks,
    split_into_sentences,
    pack_sentences_into_chunks,
    join_audio_chunks,
)


# --- Text Utils Tests ---

def test_split_text_into_chunks():
    text = "This is a short sentence. Here is a much longer sentence that is long enough to need chunking."
    chunks = split_text_into_chunks(text, max_chars=50)
    assert len(chunks) > 1
    for chunk in chunks:
        assert len(chunk) <= 50

def test_split_text_paragraphs():
    text = "First paragraph.\n\nSecond paragraph."
    chunks = split_text_into_chunks(text, max_chars=100)
    assert len(chunks) == 2
    assert "First paragraph." in chunks[0]
    assert "Second paragraph." in chunks[1]

# --- Sentence splitting (quote-aware) ---

def test_split_into_sentences_basic():
    assert split_into_sentences("One sentence here. Another one there! Third one?") == [
        "One sentence here.", "Another one there!", "Third one?",
    ]

def test_split_into_sentences_keeps_quoted_question_together():
    """Punctuation inside quotes is NOT a sentence boundary."""
    text = 'She asked, kind of like: "Will it work? By when then?", right?'
    assert split_into_sentences(text) == [text]

def test_split_into_sentences_brackets():
    assert split_into_sentences("This is (I think so. Yes) correct. All done.") == [
        "This is (I think so. Yes) correct.", "All done.",
    ]

def test_split_into_sentences_unbalanced_quote_falls_back():
    """An unmatched quote must not swallow the rest into one giant sentence."""
    assert split_into_sentences('One. Two is off " here. Three.') == [
        "One.", 'Two is off " here.', "Three.",
    ]

def test_split_into_sentences_apostrophe_is_not_a_quote():
    assert split_into_sentences("He said don't worry. Then he left.") == [
        "He said don't worry.", "Then he left.",
    ]

def test_split_into_sentences_decimal_not_split():
    """A period not followed by a space is not a sentence boundary."""
    assert split_into_sentences("It costs 3.5 million. We left at 8.30 in the morning.") == [
        "It costs 3.5 million.", "We left at 8.30 in the morning.",
    ]

def test_split_into_sentences_repeated_punct():
    assert split_into_sentences("One... Two?! Three.") == [
        "One...", "Two?!", "Three.",
    ]

# --- Packing ---

def test_pack_sentences_respects_max_chars():
    sents = ["A" * 30 + ".", "B" * 30 + ".", "C" * 30 + "."]
    chunks = pack_sentences_into_chunks(sents, max_chars=70)
    assert all(len(c) <= 70 for c in chunks)
    assert "".join(chunks).count("A") == 30

def test_pack_sentences_splits_oversized_sentence_at_commas():
    sent = "part one, " + "x" * 40 + ", part two, " + "y" * 40 + "."
    chunks = pack_sentences_into_chunks([sent], max_chars=60)
    assert len(chunks) > 1
    assert all(len(c) <= 60 for c in chunks)

# --- Forced word cut: prefer connector words ---

def test_forced_word_cut_prefers_connector():
    """A long fragment with no punctuation: cut BEFORE the connector, not mid-word."""
    sent = "x" * 18 + " yy or " + "z" * 18 + " ww"
    chunks = pack_sentences_into_chunks([sent], max_chars=40)
    assert len(chunks) > 1
    assert all(len(c) <= 40 for c in chunks)

def test_forced_word_cut_does_not_split_inside_connector_pair():
    """"sau khi" is ONE connector: cut before the whole pair, never between the words."""
    sent = "x" * 18 + " yy sau khi " + "z" * 14
    chunks = pack_sentences_into_chunks([sent], max_chars=30)
    assert len(chunks) > 1
    for i, chunk in enumerate(chunks):
        if i + 1 < len(chunks):
            assert not (chunk.rstrip().endswith("sau") and chunks[i + 1].lstrip().startswith("khi"))

def test_forced_word_cut_no_dangling_connector_before_pair():
    """"và sau đó": cut right before the pair, never leaving a dangling connector."""
    sent = "x" * 20 + " và sau đó " + "z" * 20
    chunks = pack_sentences_into_chunks([sent], max_chars=32)
    for i, chunk in enumerate(chunks):
        if i + 1 < len(chunks):
            assert not (chunk.rstrip().endswith("và") and chunks[i + 1].lstrip().startswith("sau"))
            assert not (chunk.rstrip().endswith("sau") and chunks[i + 1].lstrip().startswith("đó"))

def test_forced_word_cut_never_splits_pair_even_without_natural_cut():
    """Connector too close to start (below min_left) -> cut at hard limit, still not inside pair."""
    sent = ("cho đến khi " * 30).strip()
    chunks = pack_sentences_into_chunks([sent], max_chars=40)
    joined = " ".join(chunks)
    assert joined.split() == sent.split()
    for left, right in zip(chunks, chunks[1:]):
        lt, rt = left, right
        assert not (lt.rstrip().endswith("cho") and rt.lstrip().startswith("đến"))

def test_forced_word_cut_connector_too_early_is_ignored():
    """Connector making left chunk < max_chars//2 -> skip connector cut, cut at hard limit."""
    sent = "x" * 10 + " và " + "y" * 30
    chunks = pack_sentences_into_chunks([sent], max_chars=40)
    assert len(chunks) > 1

def test_forced_word_cut_no_connector_falls_back():
    """No connector: fall back to word-boundary cutting, never drop characters."""
    words = ["a" * 15, "b" * 15, "c" * 15, "d" * 15]
    sent = " ".join(words)
    chunks = pack_sentences_into_chunks([sent], max_chars=35)
    assert all(len(c) <= 35 for c in chunks)
    assert " ".join(chunks).split() == words

def test_forced_word_cut_keeps_en_token_intact():
    sent = "x" * 30 + " và <en>hello world</en> " + "y" * 20
    chunks = pack_sentences_into_chunks([sent], max_chars=40)
    assert any("<en>hello world</en>" in c for c in chunks)
    assert not any("<en>hello" in c and "world</en>" not in c for c in chunks)

def test_chunking_cuts_at_sentence_boundary_not_mid_quote():
    """Regression: cut at sentence boundary, not mid-quote with dangling comma."""
    text = (
        "The quick brown fox jumps over the lazy dog near the river bank today and runs far away. "
        "She asked, kind of like: \"Will it work? By when then?\", right? The team met on monday morning "
        "to review the plan and adjust the schedule for the coming weeks ahead while the weather stayed "
        "sunny and warm over the whole region and everyone felt much better afterwards that day too, "
        "and the team went home quite happy with the outcome."
    )
    assert len(text) > 384
    chunks = split_text_into_chunks(text, max_chars=384)
    assert len(chunks) == 2
    assert not any(c.lstrip().startswith(",") for c in chunks)

# --- Audio Utils Tests ---

def test_linear_overlap_add():
    frame_len = 100
    stride = 50
    frame1 = np.ones(frame_len, dtype=np.float32)
    frame2 = np.ones(frame_len, dtype=np.float32)
    frames = [frame1, frame2]
    out = _linear_overlap_add(frames, stride)
    assert out.shape == (150,)
    assert np.any(out != 0)
    assert np.allclose(out[50:100], 1.0)

def test_linear_overlap_add_empty():
    assert _linear_overlap_add([], 50).shape == (0,)

def test_join_audio_chunks_simple():
    chunks = [np.ones(100), np.zeros(100)]
    joined = join_audio_chunks(chunks, sr=16000)
    assert joined.shape == (200,)
    assert np.array_equal(joined[:100], np.ones(100))
    assert np.array_equal(joined[100:], np.zeros(100))

def test_join_audio_chunks_silence():
    chunks = [np.ones(100), np.ones(100)]
    sr = 16000
    silence_p = 0.1
    joined = join_audio_chunks(chunks, sr=sr, silence_p=silence_p)
    assert joined.shape == (100 + 1600 + 100,)
    assert np.all(joined[100:1700] == 0)

def test_join_audio_chunks_crossfade():
    chunks = [np.ones(1000), np.zeros(1000)]
    sr = 16000
    crossfade_p = 0.01
    joined = join_audio_chunks(chunks, sr=sr, crossfade_p=crossfade_p)
    assert joined.shape == (1000 + 1000 - 160,)
    assert joined[0] == 1.0
    assert joined[-1] == 0.0
    assert np.allclose(joined[1000 - 80], 0.5, atol=0.01)

def test_join_audio_chunks_empty():
    assert join_audio_chunks([], 16000).shape == (0,)

def test_join_audio_chunks_single():
    chunk = np.ones(100)
    assert np.array_equal(join_audio_chunks([chunk], 16000), chunk)

def test_extract_speech_ids():
    codes_str = "<|speech_100|><|speech_101|><|speech_102|>"
    assert extract_speech_ids(codes_str) == [100, 101, 102]
    assert extract_speech_ids("no speech here") == []
    assert extract_speech_ids("<|speech_abc|>") == []
