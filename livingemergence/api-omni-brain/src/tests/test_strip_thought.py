from omnipool import server


def test_strip_thought_removes_the_reasoning_channel():
    f = server.strip_thought
    assert f("<|channel>thought\nlong plan\n<channel|>NONE") == "NONE"
    assert f("reasoning without opener<channel|>answer") == "answer"
    assert f("a <|channel>x<channel|>b<|channel>y<channel|> c") == "a b c"
    assert f("plain answer") == "plain answer" and f("") == ""
