from terminal_nexus.ai.intent_classifier import classify_intent

def test_intent_classify():
    assert classify_intent('please search the web') == 'search'
    assert classify_intent('run this bash') == 'run'
    assert classify_intent('code this feature') == 'code'
    assert classify_intent('summarize this') == 'summarize'
    assert classify_intent('what is the weather?') == 'ask'
