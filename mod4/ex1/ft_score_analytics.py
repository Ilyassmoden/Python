import sys


def main() -> None:
    print("=== Player Score Analytics")
    Score_processed: list = []
    for ar in sys.argv[1:]:
        try:
            temp = int(ar)
        except ValueError:
            print(f"Invalid parameter: '{ar}'")
        else:
            Score_processed.append(temp)
    if len(Score_processed) == 0:
        print("No scores provided. Usage: python3 "
              "ft_score_analytics.py <score1> <score2> ...")
        return
    else:
        print(f"scores processed: {Score_processed}")
        information_list: list = [len(Score_processed), sum(Score_processed),
                                  (sum(Score_processed)
                                   / len(Score_processed)),
                                  max(Score_processed), min(Score_processed),
                                  (max(Score_processed)
                                   - min(Score_processed))]
        name_info: list = ["Total Players:", "Total score:",
                           "Average score:", "Hight score:",
                           "Low score:", "score range:"]
        for info in range(len(information_list)):
            print(name_info[info], information_list[info])


if __name__ == "__main__":
    main()
