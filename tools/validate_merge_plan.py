"""Check a review-only synthetic plan; does not emit device commands."""
import json
import sys
from collections import Counter

CATEGORIES = ['tags', 'regions', 'addresses', 'address-groups', 'applications',
              'application-groups', 'application-filters', 'services', 'service-groups',
              'profiles', 'profile-groups', 'log-settings', 'pre-rulebase', 'post-rulebase']


def validate_plan(document):
    scopes = document['scope']
    if not scopes or len(set(scopes)) != len(scopes):
        raise ValueError('scope must be nonempty and unique')
    if document['category_order'] != CATEGORIES:
        raise ValueError('category order differs from this documented fixture')
    expected = {(scope, category) for scope in scopes for category in CATEGORIES}
    actual = [(step['scope'], step['category']) for step in document['steps']]
    if set(actual) != expected or any(n != 1 for n in Counter(actual).values()):
        raise ValueError('missing, duplicate or unknown scope/category entry')
    order = [CATEGORIES.index(step['category']) for step in document['steps']]
    if order != sorted(order):
        raise ValueError('definitions must precede dependent categories in this fixture')
    if any(step['operation'] != 'review-only' for step in document['steps']):
        raise ValueError('only review-only operations are allowed')
    return {'scopes': len(scopes), 'categories': len(CATEGORIES),
            'review_entries': len(actual), 'device_changes': 0}


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as handle:
        print(json.dumps(validate_plan(json.load(handle)), indent=2))
