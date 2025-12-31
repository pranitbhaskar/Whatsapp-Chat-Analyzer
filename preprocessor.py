import pandas as pd
import re
import datetime as dt


def process(chats):
    # Combine both 24h and 12h formats in one pattern
    pattern = r'\d{1,2}/\d{1,2}/\d{2},\s\d{1,2}:\d{2}(?:\u202F|\s)?(?:[apAP][mM])?\s?-\s'

    raw_messages = re.split(pattern, chats)[1:]
    dates = re.findall(pattern, chats)

    users = []
    cleaned_messages = []

    df = pd.DataFrame({'user_messages': raw_messages, 'date': dates})

    # Clean invisible unicode chars (like \u202f)
    df['date'] = df['date'].str.replace('\u202f', ' ', regex=False).str.strip()

    # Try parsing both time formats
    def parse_date(text):
        for fmt in ['%d/%m/%y, %H:%M -', '%d/%m/%y, %I:%M %p -']:
            try:
                return dt.datetime.strptime(text, fmt)
            except:
                continue
        return pd.NaT  # Not a Time (if both fail)

    df['date'] = df['date'].apply(parse_date)

    # Drop rows where date couldn't be parsed
    df = df.dropna(subset=['date'])

    for message in df['user_messages']:
        entry = re.split(r'([\w\W]+?):\s', message, maxsplit=1)
        if len(entry) > 2:
            users.append(entry[1])
            cleaned_messages.append(entry[2])
        else:
            users.append("group_notification")
            cleaned_messages.append(entry[0])

    df['user'] = users
    df['Message'] = cleaned_messages
    df.drop(columns=['user_messages'], inplace=True)

    # Add date components
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month_name()
    df['month_num']=df['date'].dt.month
    df['day'] = df['date'].dt.day
    df['Hour'] = df['date'].dt.hour
    df['Minute'] = df['date'].dt.minute
    df['only_date']=df['date'].dt.date
    df['day_name']=df['date'].dt.day_name()

    period=[]
    for hour in df[['only_date','Hour']]['Hour']:
        if hour==23:
            period.append(str(hour)+"-"+str('00'))
        elif hour==0:
            period.append(str('00')+"-"+str(hour+1))
        else:
            period.append(str(hour)+"-"+str(hour+1))
    df['period']=period
    return df
