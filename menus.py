from telegram import InlineKeyboardButton
from config import (
    K1_SERV1_IP,
    K2_SERV1_IP,
    K2_SERV2_IP,
    K3_SERV1_IP,
    K3_SERV2_IP,
    DC_SERV1_IP,
    DC_SERV2_IP,
    DC_SERV3_IP
)


CONFIRMATION_MENU = {
    "ping": "Провести пинг?",
    "restart_server": "Перезагрузить сервер?",
    "stop_zenon": "Завершить процесс Zenon?",
    "start_zenon": "Запустить процесс Zenon?",
    "restart_zenon": "Перезапустить процесс Zenon?",
    "restart_vista": "Перезапустить Vista?",
    # "sighup_telegraf": "SIGHUP Telegraf?",
    "sigkill_alarm_bot": "SIGKILL Alarm Bot?"
}

MAIN_MENU = [
    ["Альфа", "Бета"],
    ["Парковка", "Компрессор"]
]

SUB_MENU = {
    "Альфа": [
        [K1_SERV1_IP], 
        ["Назад"]
    ],
    "Бета": [
        [K3_SERV1_IP, K3_SERV2_IP], 
        ["Назад"]
    ],
    "Парковка": [
        [K2_SERV1_IP, K2_SERV2_IP], 
        ["Назад"]
    ],
    "Компрессор": [
        [DC_SERV1_IP, DC_SERV2_IP], 
        ["Назад", DC_SERV3_IP]
    ],
}

INLINE_MENU = {
    K1_SERV1_IP: [
        [
            InlineKeyboardButton("Пинг", callback_data=f"ping|{K1_SERV1_IP}"), 
            InlineKeyboardButton("Перезагрузка сервера", callback_data="restart_server")
        ],
        [
            InlineKeyboardButton("Zenon Runtime", callback_data="zenon"),
            InlineKeyboardButton("NLopcTE", callback_data="nlopcte")
        ]
    ],
    K3_SERV1_IP: [
        [
            InlineKeyboardButton("Пинг", callback_data=f"ping|{K3_SERV1_IP}"), 
            InlineKeyboardButton("Перезагрузка сервера", callback_data="restart_server")
        ],
        [
            InlineKeyboardButton("TAC Vista Server", callback_data="vista")
        ]
    ], 
    K3_SERV2_IP: [
        [
            InlineKeyboardButton("Пинг", callback_data=f"ping|{K3_SERV2_IP}"), 
            InlineKeyboardButton("Перезагрузка сервера", callback_data="restart_server")
        ],
        [
            InlineKeyboardButton("Zenon Runtime", callback_data="zenon")
        ]
    ], 
    K2_SERV1_IP: [
        [
            InlineKeyboardButton("Пинг", callback_data=f"ping|{K2_SERV1_IP}"), 
            InlineKeyboardButton("Перезагрузка сервера", callback_data="restart_server")
        ],
        [
            InlineKeyboardButton("Zenon Runtime", callback_data="zenon")
        ]
    ], 
    K2_SERV2_IP: [
        [
            InlineKeyboardButton("Пинг", callback_data=f"ping|{K2_SERV2_IP}"), 
            InlineKeyboardButton("Перезагрузка сервера", callback_data="restart_server")
        ]
    ],
    DC_SERV1_IP: [
        [
            InlineKeyboardButton("Пинг", callback_data=f"ping|{DC_SERV1_IP}"), 
            InlineKeyboardButton("Перезагрузка сервера", callback_data="restart_server")
        ]
    ], 
    DC_SERV2_IP: [
        [
            InlineKeyboardButton("Пинг", callback_data=f"ping|{DC_SERV2_IP}"), 
            InlineKeyboardButton("Перезагрузка сервера", callback_data="restart_server")
        ],
        [
            InlineKeyboardButton("Zenon Runtime", callback_data="zenon")
        ]
    ], 
    DC_SERV3_IP: [
        [
            InlineKeyboardButton("Пинг", callback_data=f"ping|{DC_SERV3_IP}"), 
            InlineKeyboardButton("Перезагрузка сервера", callback_data="restart_server")
        ],
        [
            InlineKeyboardButton("Telegraf", callback_data="telegraf"),
            InlineKeyboardButton("Alarm Bot", callback_data="alarm_bot")
        ]
    ], 
}

INLINE_SUB_MENU = {
    "vista": [
        [
            InlineKeyboardButton("Restart Vista", callback_data="restart_vista")
        ],
        [
            InlineKeyboardButton("Назад", callback_data=K3_SERV1_IP)
        ]
    ],
    "zenon": [
        [
            InlineKeyboardButton("Завершить процесс", callback_data="stop_zenon"), 
            InlineKeyboardButton("Запустить процесс", callback_data="start_zenon")
        ],
        [
            InlineKeyboardButton("Перезапустить процесс", callback_data="restart_zenon"),
            InlineKeyboardButton("Назад", callback_data=K3_SERV2_IP)
        ]
    ]

}