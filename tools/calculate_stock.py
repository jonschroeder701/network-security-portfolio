"""Variant-specific planning arithmetic for synthetic inventory."""
import json
import sys


def deficit(item):
    if not item.get('sku') or not item.get('site'):
        return {'status': 'incomplete identity', 'order_quantity': None}
    fields = ['on_hand', 'reserved', 'incoming', 'target']
    if any(item.get(key) is None for key in fields):
        return {'status': 'unknown quantity', 'order_quantity': None}
    if any(not isinstance(item[k], int) or isinstance(item[k], bool) or item[k] < 0 for k in fields):
        raise ValueError('quantities must be nonnegative integers or null')
    if item['reserved'] > item['on_hand']:
        raise ValueError('reserved stock exceeds on-hand stock')
    available = item['on_hand'] - item['reserved'] + item['incoming']
    return {'status': 'planning result', 'available_after_incoming': available,
            'order_quantity': max(0, item['target'] - available)}


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as handle:
        document = json.load(handle)
    print(json.dumps([{'site': x.get('site'), 'sku': x.get('sku'), **deficit(x)}
                      for x in document['items']], indent=2))
