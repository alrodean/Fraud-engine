import rules

def test_over_10000():
    test_dict = {
    "amount": 10000
    }
    assert rules.over_10000(test_dict) == False

def test_under_10000():
    test_dict = {
    "amount": 10000
}
    assert rules.just_below_limit(test_dict) == True

def test_over_10001():
    test_dict = {
    "amount": 10001
    }
    assert rules.over_10000(test_dict) == True

def test_just_under_8999():
    test_dict = {
    "amount": 8999
    }
    assert rules.just_below_limit(test_dict) == False

def test_just_under_9000():
    test_dict = {
    "amount": 9000
    }
    assert rules.just_below_limit(test_dict) == True
def test_just_under_10001():
    test_dict = {
    "amount": 10001
    }
    assert rules.just_below_limit(test_dict) == False


def test_time_0100():
    test_time = {
        "amount": 9700,
        "time" : "0100",
        "status": []
    }
    
    rules.check_flagged([test_time])
    rules.transact_time([test_time])
    rules.set_flags([test_time])
    assert len(test_time['status']) == 2