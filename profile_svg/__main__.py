from decimal import Decimal
from fontTools.ttLib import TTFont

from .code2svg.animations import BezierCurve
from .code2svg.cli import parse_config
from .code2svg.core import SVGCode, SVGCodeArea
from .code2svg.tokens import (
    colors,
    js,
    punctuation,
    Token,
    space,
)


def main():
    config = parse_config()

    code = SVGCodeArea(
        [
            [
                Token('// developer.js', colors.comment)
            ],
            [
                js.class_,
                space,
                Token('Developer', colors.class_or_type),
                space,
                punctuation.curly_parenthesis_open
            ],
            [
                *([space] * 4),
                Token('constructor', colors.function),
                punctuation.parenthesis_open,
                Token('name', colors.default),
                punctuation.comma,
                space,
                Token('info', colors.default),
                punctuation.parenthesis_close,
                space,
                punctuation.curly_parenthesis_open
            ],
            [
                *([space] * 8),
                js.this,
                punctuation.dot,
                Token('name', colors.property),
                space,
                punctuation.eq,
                space,
                Token('name', colors.default),
                punctuation.semicolon,
            ],
            [
                *([space] * 8),
                js.this,
                punctuation.dot,
                Token('info', colors.property),
                space,
                punctuation.eq,
                space,
                Token('info', colors.default),
                punctuation.semicolon,
            ],
            [
                *([space] * 4),
                punctuation.curly_parenthesis_close
            ],
            [],
            [
                *([space] * 4),
                Token('sayHello', colors.function),
                punctuation.parenthesis_open,
                punctuation.parenthesis_close,
                space,
                punctuation.curly_parenthesis_open
            ],
            [
                *([space] * 8),
                Token('console', colors.default),
                punctuation.dot,
                Token('log', colors.function),
                punctuation.parenthesis_open,
            ],
            [
                *([space] * 12),
                js.backtick,
                Token("Hi, I\'m ", colors.string),
                punctuation.dollar,
                punctuation.curly_parenthesis_open,
                js.this,
                punctuation.dot,
                Token('name', colors.property),
                punctuation.curly_parenthesis_close,
                Token(
                    ', a passionate full-stack developer and sysadmin!',
                    colors.string,
                ),
                js.backtick,
            ],
            [
                *([space] * 8),
                punctuation.parenthesis_close,
                punctuation.semicolon
            ],
            [
                *([space] * 4),
                punctuation.curly_parenthesis_close,
            ],
            [
                punctuation.curly_parenthesis_close,
            ],
            [],
            [
                js.const,
                space,
                Token('jps4242', colors.default),
                space,
                punctuation.eq,
                space,
                js.new,
                space,
                Token('Developer', colors.class_or_type),
                punctuation.parenthesis_open,
                punctuation.single_quote,
                Token('jps4242', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.curly_parenthesis_open,
            ],
            [
                *([space] * 4),
                Token('languages', colors.property),
                punctuation.colon,
                space,
                punctuation.square_bracket_open,
            ],
            [
                *([space] * 8),
                punctuation.single_quote,
                Token('Python', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('JavaScript', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('TypeScript', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('HTML', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('CSS', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('SQL', colors.string),
                punctuation.single_quote,
            ],
            [
                *([space] * 4),
                punctuation.square_bracket_close,
                punctuation.comma,
            ],
            [
                *([space] * 4),
                Token('interests', colors.property),
                punctuation.colon,
                space,
                punctuation.square_bracket_open,
            ],
            [
                *([space] * 8),
                punctuation.single_quote,
                Token('Building useful software', colors.string),
                punctuation.single_quote,
                punctuation.comma,
            ],
            [
                *([space] * 8),
                punctuation.single_quote,
                Token('Learning new technologies', colors.string),
                punctuation.single_quote,
                punctuation.comma,
            ],
            [
                *([space] * 8),
                punctuation.single_quote,
                Token('Solving interesting problems', colors.string),
                punctuation.single_quote,
                punctuation.comma,
            ],
            [
                *([space] * 4),
                punctuation.square_bracket_close,
                punctuation.comma,
            ],
            [
                *([space] * 4),
                Token('technologies', colors.property),
                punctuation.colon,
                space,
                punctuation.curly_parenthesis_open,
            ],
            [
                *([space] * 8),
                Token('frontend', colors.property),
                punctuation.colon,
                space,
                punctuation.square_bracket_open,
                punctuation.single_quote,
                Token('Vue.js', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('Vite', colors.string),
                punctuation.single_quote,
                punctuation.square_bracket_close,
                punctuation.comma,
            ],
            [
                *([space] * 8),
                Token('backend', colors.property),
                punctuation.colon,
                space,
                punctuation.square_bracket_open,
                punctuation.single_quote,
                Token('FastAPI', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('Node.js', colors.string),
                punctuation.single_quote,
                punctuation.square_bracket_close,
                punctuation.comma,
            ],
            [
                *([space] * 8),
                Token('data', colors.property),
                punctuation.colon,
                space,
                punctuation.curly_parenthesis_open,
            ],
            [
                *([space] * 12),
                Token('databases', colors.property),
                punctuation.colon,
                space,
                punctuation.square_bracket_open,
                punctuation.single_quote,
                Token('PostgreSQL', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('Redis', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('SQLite', colors.string),
                punctuation.single_quote,
                punctuation.square_bracket_close,
                punctuation.comma,
            ],
            [
                *([space] * 12),
                Token('storage', colors.property),
                punctuation.colon,
                space,
                punctuation.square_bracket_open,
                punctuation.single_quote,
                Token('MinIO', colors.string),
                punctuation.single_quote,
                punctuation.square_bracket_close,
                punctuation.comma,
            ],
            [
                *([space] * 8),
                punctuation.curly_parenthesis_close,
                punctuation.comma,
            ],
            [
                *([space] * 8),
                Token('tools', colors.property),
                punctuation.colon,
                space,
                punctuation.square_bracket_open,
            ],
            [
                *([space] * 12),
                punctuation.single_quote,
                Token('Linux', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('Docker', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('Podman', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('VS Code', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('GitHub', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('Gitea', colors.string),
                punctuation.single_quote,
                punctuation.comma,
                space,
                punctuation.single_quote,
                Token('Git', colors.string),
                punctuation.single_quote,
            ],
            [
                *([space] * 8),
                punctuation.square_bracket_close,
                punctuation.comma,
            ],
            [
                *([space] * 4),
                punctuation.curly_parenthesis_close,
                punctuation.comma,
            ],
            [
                punctuation.curly_parenthesis_close,
                punctuation.parenthesis_close,
                punctuation.semicolon,
            ],
            [
                Token('jps4242', colors.default),
                punctuation.dot,
                Token('sayHello', colors.function),
                punctuation.parenthesis_open,
                punctuation.parenthesis_close,
                punctuation.semicolon,
            ],
        ],
        animation=True,
        background=True,
        animation_delay=Decimal('0.1'),
        padding_bottom=16,
        animation_duration=Decimal('0.8'),
    )

    terminal = SVGCodeArea(
        [
            [
                punctuation.dollar,
                space,
                Token('node ./developer.js', colors.default),
            ],
            [
                Token(
                    (
                        "Hi, I'm jps4242, a passionate full-stack developer a"
                        'nd sysadmin!'
                    ),
                    colors.default,
                )
            ],
            *([[punctuation.dollar]] * 3),
            [
                punctuation.dollar,
                space,
                Token('date', colors.default),
            ],
            [
                Token('Fri Nov  6 09:42:23 AM CET 2026', colors.default)
            ],
            [
                Token('# A normal day in software development', colors.default)
            ],
            [
                punctuation.dollar,
            ],
            [
                punctuation.dollar,
                space,
                Token('git log --oneline', colors.default),
            ],
            [
                Token('a3f2c91 Actually the final fix', colors.default)
            ],
            [
                Token('9db4c1d Final fix', colors.default)
            ],
            [
                Token('b4d7e20 One last thing', colors.default)
            ],
            [
                Token('c8a1f53 Fix additional bug', colors.default)
            ],
            [
                Token('d2e9b04 Fix bug', colors.default)
            ],
            [
                Token('e6c3a72 Update files', colors.default)
            ],
            [
                punctuation.dollar,
            ],
            [
                punctuation.dollar,
                space,
                Token('develop', colors.default)
            ],
            [
                Token('[INFO]  IDE launched', colors.default)
            ],
            [
                Token('[INFO]  58 browser tabs opened', colors.default)
            ],
            [
                Token(
                    '[WARN]  All tests passed on the first attempt',
                    colors.default,
                )
            ],
            [
                Token('[ERROR] Bug', colors.default)
            ],
            [
                Token('[DEBUG]', colors.default)
            ],
            [
                Token('[INFO]  Fixed bug (AFAIK)', colors.default)
            ],
            [
                Token('[ERROR] 42 more bugs', colors.default)
            ],
            [
                Token('[INFO]  Attempting to fix', colors.default)
            ],
            [
                Token(
                    (
                        '[  41.123456] Out of memory: Killed process 4242 (de'
                        'velop)'
                    ),
                    colors.default,
                )
            ],
            [
                punctuation.dollar
            ],
            [
                punctuation.dollar,
                space,
                Token('sudo fix-everything', colors.default),
            ],
            [
                Token(
                    'sudo: fix-everything: command not found', colors.default
                ),
            ],
            [
                punctuation.dollar
            ],
            [
                punctuation.dollar,
                space,
                Token('search-for-bugs', colors.default),
            ],
            [
                Token('[INFO]  Scanning...', colors.default),
            ],
            [
                Token(
                    '[  42.424242] Kernel panic - not syncing: Machine cra',
                    colors.default,
                ),
            ],
        ],
        animation_timing_function=[
            BezierCurve(
                # `node ./developer.js`
                [
                    (Decimal('0'), Decimal('0')),
                    (Decimal('0.1'), Decimal('0.0289')),
                ]
            ),
            BezierCurve(
                # output of `node ./developer.js`
                [
                    (Decimal('0.1'), Decimal('0.0289')),
                    (Decimal('0.100001'), Decimal('0.119')),
                ]
            ),
            BezierCurve(
                # press enter
                [
                    (Decimal('0.100001'), Decimal('0.119')),
                    (Decimal('0.11'), Decimal('0.1204')),
                ]
            ),
            BezierCurve(
                # press enter
                [
                    (Decimal('0.11'), Decimal('0.1204')),
                    (Decimal('0.117'), Decimal('0.1218')),
                ]
            ),
            BezierCurve(
                # press enter
                [
                    (Decimal('0.117'), Decimal('0.1218')),
                    (Decimal('0.124'), Decimal('0.123')),
                ]
            ),
            BezierCurve(
                # `date`
                [
                    (Decimal('0.124'), Decimal('0.123')),
                    (Decimal('0.136'), Decimal('0.132')),
                ]
            ),
            BezierCurve(
                # output of `date`
                [
                    (Decimal('0.136'), Decimal('0.132')),
                    (Decimal('0.1360001'), Decimal('0.23')),
                ]
            ),
            BezierCurve(
                # press enter
                [
                    (Decimal('0.1360001'), Decimal('0.23')),
                    (Decimal('0.16'), Decimal('0.2322')),
                ]
            ),
            BezierCurve(
                # `git log --oneline`
                [
                    (Decimal('0.16'), Decimal('0.2322')),
                    (Decimal('0.2'), Decimal('0.2565')),
                ]
            ),
            BezierCurve(
                # output of `git log --oneline`
                [
                    (Decimal('0.2'), Decimal('0.2565')),
                    (Decimal('0.2000001'), Decimal('0.439')),
                ]
            ),
            BezierCurve(
                # press enter
                [
                    (Decimal('0.2000001'), Decimal('0.439')),
                    (Decimal('0.22'), Decimal('0.4401')),
                ]
            ),
            BezierCurve(
                # `develop`
                [
                    (Decimal('0.22'), Decimal('0.4401')),
                    (Decimal('0.25'), Decimal('0.4521')),
                ]
            ),
            BezierCurve(
                [
                    (Decimal('0.25'), Decimal('0.4521')),
                    (Decimal('0.28'), Decimal('0.4521')),
                ]
            ),
            BezierCurve(
                # output of `develop`: `[INFO]  IDE launched`
                [
                    (Decimal('0.28'), Decimal('0.4521')),
                    (Decimal('0.280001'), Decimal('0.4801')),
                ]
            ),
            BezierCurve(
                [
                    (Decimal('0.280001'), Decimal('0.4801')),
                    (Decimal('0.29'), Decimal('0.4801')),
                ]
            ),
            BezierCurve(
                # output of `develop`: `[INFO]  58 browser tabs opened`
                [
                    (Decimal('0.29'), Decimal('0.4801')),
                    (Decimal('0.290001'), Decimal('0.5213')),
                ]
            ),
            BezierCurve(
                [
                    (Decimal('0.290001'), Decimal('0.5213')),
                    (Decimal('0.322'), Decimal('0.5213')),
                ]
            ),
            BezierCurve(
                # output of `develop`:
                # `[WARN]  All tests passed on the first attempt`
                [
                    (Decimal('0.322'), Decimal('0.5213')),
                    (Decimal('0.3220001'), Decimal('0.5842')),
                ]
            ),
            BezierCurve(
                [
                    (Decimal('0.3220001'), Decimal('0.5842')),
                    (Decimal('0.344'), Decimal('0.5842')),
                ]
            ),
            BezierCurve(
                # output of `develop`: `[ERROR] Bug`
                [
                    (Decimal('0.344'), Decimal('0.5842')),
                    (Decimal('0.3440001'), Decimal('0.5996')),
                ]
            ),
            BezierCurve(
                [
                    (Decimal('0.3440001'), Decimal('0.5996')),
                    (Decimal('0.35'), Decimal('0.5996')),
                ]
            ),
            BezierCurve(
                # output of `develop`: `[DEBUG]`
                [
                    (Decimal('0.35'), Decimal('0.5996')),
                    (Decimal('0.350001'), Decimal('0.6093')),
                ]
            ),
            BezierCurve(
                [
                    (Decimal('0.350001'), Decimal('0.6093')),
                    (Decimal('0.408'), Decimal('0.6093')),
                ]
            ),
            BezierCurve(
                # output of `develop`: `[INFO]  Fixed bug (AFAIK)`
                [
                    (Decimal('0.408'), Decimal('0.6093')),
                    (Decimal('0.4080001'), Decimal('0.6443')),
                ]
            ),
            BezierCurve(
                [
                    (Decimal('0.4080001'), Decimal('0.6443')),
                    (Decimal('0.422'), Decimal('0.6443')),
                ]
            ),
            BezierCurve(
                # output of `develop`: `[ERROR] 42 more bugs`
                [
                    (Decimal('0.422'), Decimal('0.6443')),
                    (Decimal('0.4220001'), Decimal('0.6732')),
                ]
            ),
            BezierCurve(
                [
                    (Decimal('0.4220001'), Decimal('0.6732')),
                    (Decimal('0.444'), Decimal('0.6732')),
                ]
            ),
            BezierCurve(
                # output of `develop`: `[INFO]  Attempting to fix`
                [
                    (Decimal('0.444'), Decimal('0.6732')),
                    (Decimal('0.4440001'), Decimal('0.7085')),
                ]
            ),
            BezierCurve(
                [
                    (Decimal('0.4440001'), Decimal('0.7085')),
                    (Decimal('0.53'), Decimal('0.7085')),
                ]
            ),
            BezierCurve(
                # `[  41.123456] Out of memory: Killed process 4242 (develop)`
                [
                    (Decimal('0.53'), Decimal('0.7085')),
                    (Decimal('0.530001'), Decimal('0.79')),
                ]
            ),
            BezierCurve(
                # press enter
                [
                    (Decimal('0.530001'), Decimal('0.79')),
                    (Decimal('0.61'), Decimal('0.793')),
                ]
            ),
            BezierCurve(
                # `sudo fix-everything`
                [
                    (Decimal('0.61'), Decimal('0.793')),
                    (Decimal('0.67'), Decimal('0.8065')),
                    (Decimal('0.7426'), Decimal('0.82')),
                ]
            ),
            BezierCurve(
                # output of `sudo fix-everything`
                [
                    (Decimal('0.7426'), Decimal('0.82')),
                    (Decimal('0.74260001'), Decimal('0.8758')),
                ]
            ),
            BezierCurve(
                # press enter
                [
                    (Decimal('0.74260001'), Decimal('0.8758')),
                    (Decimal('0.81'), Decimal('0.88')),
                ]
            ),
            BezierCurve(
                # `search-for-bugs`
                [
                    (Decimal('0.81'), Decimal('0.88')),
                    (Decimal('0.92'), Decimal('0.9')),
                ]
            ),
            BezierCurve(
                [
                    (Decimal('0.92'), Decimal('0.9')),
                    (Decimal('0.924'), Decimal('0.9')),
                ]
            ),
            BezierCurve(
                # output of `search-for-bugs`: `[INFO]  Scanning...`
                [
                    (Decimal('0.924'), Decimal('0.9')),
                    (Decimal('0.9240001'), Decimal('0.9266')),
                ]
            ),
            BezierCurve(
                [
                    (Decimal('0.9240001'), Decimal('0.9266')),
                    (Decimal('0.9999'), Decimal('0.9266')),
                ]
            ),
            BezierCurve(
                # `[  42.424242] Kernel panic - not syncing: Machine cra`
                [
                    (Decimal('0.9999'), Decimal('0.9266')),
                    (Decimal('1'), Decimal('1')),
                ]
            ),
        ],
        animation=True,
        background=True,
        line_numbers=False,
        animation_duration=Decimal('13'),
        animation_fade_in_duration=Decimal('0'),
    )

    svg = SVGCode(
        [code, terminal],
        TTFont(config.font_file),
        color_scheme='dark',
        line_height=17,
        line_factor=1.45,
        accessibility=config.accessibility,
    ).render(allow_css=config.css)

    config.output_file.write_text(svg.to_string(config.pretty_output))

if __name__ == '__main__':
    main()
