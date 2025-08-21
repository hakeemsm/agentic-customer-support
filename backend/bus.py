# Simple event bus for pub/sub

subscribers = {}

def subscribe(event_type, handler):
    if event_type not in subscribers:
        subscribers[event_type] = []
    subscribers[event_type].append(handler)

def publish_event(event_type, payload):
    handlers = subscribers.get(event_type, [])
    for h in handlers:
        h(payload)
