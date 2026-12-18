import pytest
from agents import pick_label

def test_pick_label_accepts_clean_label():
    assert pick_label("University", ("University", "Other")) == "University"

def test_pick_label_accepts_label_prefix():
    assert pick_label("Category: Assignment", ("Assignment", "Exam")) == "Assignment"

def test_pick_label_rejects_unexpected_output():
    with pytest.raises(ValueError):
        pick_label("Probably university", ("University", "Other"))
