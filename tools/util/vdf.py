VdfNode = dict[str, "str | VdfNode"]


INDENT: str = "\t"
ESCAPES: dict[str, str] = {"\\": "\\\\", "\"": "\\\"", "\n": "\n", "\r": "", "\t": "\t"}


def quote(text: str) -> str:
    return "\"" + "".join(ESCAPES.get(char, char) for char in text) + "\""


def dump_lines(node: VdfNode, depth: int = 0) -> list[str]:
    lines = []
    for key, value in node.items():
        if isinstance(value, dict):
            lines.append(f"{INDENT * depth}{quote(key)}")
            lines.append(f"{INDENT * depth}{{")
            lines.extend(dump_lines(value, depth + 1))
            lines.append(f"{INDENT * depth}}}")
        else:
            lines.append(f"{INDENT * depth}{quote(key)}{INDENT}{quote(value)}")
    return lines


def dumps(node: VdfNode) -> str:
    return "\n".join(dump_lines(node)) + "\n"




'''                                                                                                                '''
'''       `7MM"""Mq.`7MM"""Mq.       db     `7MM"""YMM  `7MN.   `7MF'     db     `7MM"""Mq. `7MMF' .M"""bgd        '''
'''         MM   `MM. MM   `MM.     ;MM:      MM    `7    MMN.    M      ;MM:      MM   `MM.  MM  ,MI    "Y        '''
'''         MM   ,M9  MM   ,M9     ,V^MM.     MM   d      M YMb   M     ,V^MM.     MM   ,M9   MM  `MMb.            '''
'''         MMmmdM9   MMmmdM9     ,M  `MM     MMmmMM      M  `MN. M    ,M  `MM     MMmmdM9    MM    `YMMNq.        '''
'''         MM        MM  YM.     AbmmmqMA    MM   Y  ,   M   `MM.M    AbmmmqMA    MM  YM.    MM  .     `MM        '''
'''         MM        MM   `Mb.  A'     VML   MM     ,M   M     YMM   A'     VML   MM   `Mb.  MM  Mb     dM        '''
'''       .JMML.    .JMML. .JMM.AMA.   .AMMA.JMMmmmmMMM .JML.    YM .AMA.   .AMMA.JMML. .JMM.JMML.P"Ybmmd"         '''
'''                                                                                                                '''
'''                 Licensed under the Apache License, Version 2.0.  See LICENSE.md for more info.                 '''
'''                                     Copyright © 2026. All rights reserved.                                     '''
'''                                                                                                                '''