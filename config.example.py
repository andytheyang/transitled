from collections import namedtuple
Stop = namedtuple('Stop', ['line', 'stop_code'])
api_key = ['511_api_key', '511_api_key_2']
agency = 'SF'
stops = [Stop('A', '123123'), Stop('B', '456456')]
ignored_alert_text = ['Elevator Out Of Service']
