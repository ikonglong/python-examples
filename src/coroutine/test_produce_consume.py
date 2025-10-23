
def consumer():
    r = ''
    print('\t[CONSUMER] start work with r:`%s`' % r)
    i = 1
    while True:
        print('\t[CONSUMER] Loop %d, before `n = yield r`, r:`%s`' % (i, r))
        # consumer 通过 yield 拿到消息，处理，又通过 yield 把结果传回
        n = yield r
        print('\t[CONSUMER] Loop %d, after `n = yield r`, r:`%s`, n:`%s`' % (i, r, n))
        if not n:
            print('\t[CONSUMER] Loop %d, consuming end. r:`%s`, n:`%s`' % (i, r, n))
            return
        print('\t[CONSUMER] Loop %d, consuming %s...' % (i, n))
        r = '200 OK'
        print('\t[CONSUMER] Loop %d, set r = `200 OK`, n:`%s`' % (i, n))
        i = i + 1

def produce(c):
    print('\n[PRODUCER] start work, send None to consumer')
    c.send(None)
    n = 0
    while n < 5:
        n = n + 1
        print('[PRODUCER] [n=%d] send n(%s) to consumer' % (n, n))
        r = c.send(n)
        print('[PRODUCER] [n=%d] consumer return `%s`' % (n, r))
    c.close()

def test_produce_consume():
    c = consumer()
    produce(c)

# The output:
# ---
# [PRODUCER] start work, send None to consumer
#         [CONSUMER] start work with r:``
#         [CONSUMER] Loop 1, before `n = yield r`, r:``
# [PRODUCER] [n=1] send n(1) to consumer
#         [CONSUMER] Loop 1, after `n = yield r`, r:``, n:`1`
#         [CONSUMER] Loop 1, consuming 1...
#         [CONSUMER] Loop 1, set r = `200 OK`, n:`1`
#         [CONSUMER] Loop 2, before `n = yield r`, r:`200 OK`
# [PRODUCER] [n=1] consumer return `200 OK`
# [PRODUCER] [n=2] send n(2) to consumer
#         [CONSUMER] Loop 2, after `n = yield r`, r:`200 OK`, n:`2`
#         [CONSUMER] Loop 2, consuming 2...
#         [CONSUMER] Loop 2, set r = `200 OK`, n:`2`
#         [CONSUMER] Loop 3, before `n = yield r`, r:`200 OK`
# [PRODUCER] [n=2] consumer return `200 OK`
# [PRODUCER] [n=3] send n(3) to consumer
#         [CONSUMER] Loop 3, after `n = yield r`, r:`200 OK`, n:`3`
#         [CONSUMER] Loop 3, consuming 3...
#         [CONSUMER] Loop 3, set r = `200 OK`, n:`3`
#         [CONSUMER] Loop 4, before `n = yield r`, r:`200 OK`
# [PRODUCER] [n=3] consumer return `200 OK`
# [PRODUCER] [n=4] send n(4) to consumer
#         [CONSUMER] Loop 4, after `n = yield r`, r:`200 OK`, n:`4`
#         [CONSUMER] Loop 4, consuming 4...
#         [CONSUMER] Loop 4, set r = `200 OK`, n:`4`
#         [CONSUMER] Loop 5, before `n = yield r`, r:`200 OK`
# [PRODUCER] [n=4] consumer return `200 OK`
# [PRODUCER] [n=5] send n(5) to consumer
#         [CONSUMER] Loop 5, after `n = yield r`, r:`200 OK`, n:`5`
#         [CONSUMER] Loop 5, consuming 5...
#         [CONSUMER] Loop 5, set r = `200 OK`, n:`5`
#         [CONSUMER] Loop 6, before `n = yield r`, r:`200 OK`
# [PRODUCER] [n=5] consumer return `200 OK`