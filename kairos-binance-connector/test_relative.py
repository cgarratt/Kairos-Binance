import unittest
from unittest.mock import patch
import datetime as dt
import market_intelligence as m

class Relative(unittest.TestCase):
    def test_closed_only(self):
        day = 86400000
        now = int(dt.datetime.now(dt.timezone.utc).timestamp()*1000)//day*day
        bars = [[t,'1','2','1','2','4',t+day-1,'5',1,0,0] for t in (now-day, now)]
        with patch.object(m, '_request', return_value=bars) as fetch:
            for symbol in sorted(m.BTC_HISTORY) + ['BTCUSDC','BTCUSDT']:
                result = m.ohlcv(symbol,'1d',1)
                self.assertEqual(result['count'],1)
                self.assertEqual(fetch.call_args.args[1]['symbol'],symbol)
                self.assertEqual(result['records'][0]['close_exclusive_ms'],now)
            fetch.return_value = [[now-2*day,'1','2','1','2','4',now-day-1,'5',1,0,0]]
            self.assertEqual(m.ohlcv('SOLBTC','1d',1)['status'],'DATA_ERROR')

    def test_isolation(self):
        with patch.object(m, '_request') as fetch:
            for s in ['BTCBTC','PLUMEBTC','VIRTUALBTC','HYPEBTC','ETH/BTC']:
                self.assertEqual(m.ohlcv(s)['status'],'DATA_ERROR')
            self.assertEqual(m.orderbook('ETHBTC')['status'],'DATA_ERROR')
            self.assertEqual(m.indicators('ETHBTC')['status'],'DATA_ERROR')
            fetch.assert_not_called()
