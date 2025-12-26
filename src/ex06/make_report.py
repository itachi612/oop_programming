import config
import analytics
from random import randint
import os



def main():

    try:
        a = analytics.Analytics([])

        digit = randint(1, 100)
        random_list = a.predict_random(digit)

        calc = analytics.Research.Calculations(random_list)
        heads, tails = calc.counts()
        frac = calc.fractions()

        check_list = a.predict_random(config.num_of_steps)
        check_calc = analytics.Research.Calculations(check_list)
        check_heads, check_tails = check_calc.counts()

        report = config.report.format(
            digit_=digit,
            tails = tails,
            heads = heads,
            frac_0=round(frac[1] * 100, 2),
            frac_1=round(frac[0] * 100, 2),
            digit_tails=check_tails,
            digit_heads=check_heads
        )

        a.save_file(report, config.file_name, config.format)

        if os.path.exists('report.txt'):
            analytics.Research().send_to_tg(config.token, config.chat_id, config.message_TRUE)
        else:
            analytics.Research().send_to_tg(config.token, config.chat_id, config.message_FALSE)

    except Exception as e:
            print(e)

if __name__ == '__main__':
    main()