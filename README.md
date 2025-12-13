# HW.parsing

Программа для парсинга токенов с сайта (Etherscan)  --  (https://etherscan.io/tokens).

# Что делает:
Получает список токенов, их цены и ссылки на них.
Сортирует токены по цене от самой высокой до самой низкой.
Выводит результат в терминал.


Данные беруться из сайта -- https://etherscan.io/tokens

как установить зависимости;
запустить в терминале команду -- pip install -r requirements.txt

запускается через команду -- python parse_crypto.py

пример работы:
5
('Wrapped liquid staked Ether 2.0', 3774.91, '/token/0x7f39c581f595b53c5cb19bd0b3f8da6c935e2ca0')
('stETH', 3089.81, '/token/0xae7ab96520de3a18e5e111b5eaab095312d7fe84')
('BNB', 887.0025, '/token/0xB8c77482e45F1F44dE1745F52C74426C631bDD52')
('Tether USD', 1.0, '/token/0xdac17f958d2ee523a2206206994597c13d831ec7')
('USDC', 0.9999, '/token/0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48')
