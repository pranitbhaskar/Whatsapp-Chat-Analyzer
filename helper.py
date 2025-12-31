from pandas.core.interchange.dataframe_protocol import DataFrame
from urlextract import URLExtract
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import emoji

extract = URLExtract()
f=open('chatting_stop_words.txt','r',encoding="utf-8")
stop_words=f.read().splitlines()
def fetch_stats(selected_user,df):
    if selected_user != 'Overall':
        df=df[df['user'] == selected_user]

    num_message=df.shape[0]
    words=[]
    for message in df['Message']:
        words.extend(message.split())
    num_words=len(words)
    selected_user_messages=df[df['user'] == selected_user]


    num_media_messages=df[df['Message']=='<Media omitted>\n'].shape[0]
    links=[]
    for message in df['Message']:
           links.extend(extract.find_urls(message))

    return num_message,num_words,num_media_messages,selected_user_messages,len(links)
def most_busy_users(df):
    # for user in df['user']:
    #     if user !='group_notifications':
    #         df=df[df['user'] == user]
    x=df['user'].value_counts().head(10)
    new_df=round(100*df['user'].value_counts()/df.shape[0],2).reset_index().rename(columns={'count':'percent','user':'name'})
    return x,new_df

def create_Word_cloud(selected_user,df):
    if selected_user!='Overall':
        df=df[df['user']==selected_user]

    temp_df = df[df['Message'] != '<Media omitted>\n']
    temp_df = temp_df[df['user'] != ('group_notification')]
    def remove_stop_words(message):
        y=[]
        for word in message.lower().split():
            if word not in stop_words:
                y.append(word)
        return ' '.join(y)

    wc=WordCloud(width=500,height=500,background_color='white',max_font_size=100)
    temp_df['Message']=temp_df['Message'].apply(remove_stop_words)
    df_wc=wc.generate(temp_df['Message'].str.cat(sep=" "))
    return df_wc

def most_common_words(selected_user,df):

    if selected_user!='Overall':
        df=df[df['user']==selected_user]
    temp_df=df[df['Message']!='<Media omitted>\n']
    temp_df=temp_df[df['user']!=('group_notification')]
    words=[]
    for message in temp_df['Message']:
        for word in message.split():
            if word not in stop_words:
                words.append(word)

    most_common_words_df=pd.DataFrame(Counter(words).most_common(10))
    return most_common_words_df
def emoji_helper(selected_user,df):
    if selected_user!='Overall':
        df=df[df['user']==selected_user]

    emojis=[]

    for message in df['Message']:
        emojis.extend([c for c in message if emoji.is_emoji(c)])

    emojis_df=pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))

    return emojis_df

def monthly_timeline(selected_user,df):
    if selected_user!='Overall':
        df=df[df['user']==selected_user]
    timeline=df.groupby(['month','year']).count()['Message'].reset_index()
    time=[]
    for i in range(timeline.shape[0]):
        time.append(timeline['month'][i]+"-"+str(timeline['year'][i]))

    timeline['time']=time
    return timeline

def daily_timeline(selected_user,df):
    if selected_user!='Overall':
        df=df[df['user']==selected_user]

    daily_timeline=df.groupby(['only_date']).count()['Message'].reset_index()

    return daily_timeline

def week_activity_map(selected_user,df):
    if selected_user!='Overall':
        df=df[df['user']==selected_user]
    return df['day_name'].value_counts()

def month_activity_map(selected_user,df):
    if selected_user!='Overall':
        df=df[df['user']==selected_user]
    return df['month'].value_counts()

def activity_heat_map(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    # Add day name
    df['day_name'] = df['date'].dt.day_name()

    # Create period like "09-10", "23-00", etc.
    df['period'] = df['Hour'].apply(lambda x: f"{x:02d}-{(x+1)%24:02d}")

    # 🛠️ Fixed: added df as the first argument to pivot_table
    activity_heatmap = pd.pivot_table(
        df,
        index='day_name',
        columns='period',
        values='Message',
        aggfunc='count'
    ).fillna(0)

    return activity_heatmap
