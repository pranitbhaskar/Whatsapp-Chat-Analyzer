import streamlit as st
import pandas as pd
import preprocessor,helper
import matplotlib.pyplot as plt
import seaborn as sns

st.sidebar.title('WhatsApp Chat Analyzer')

uploaded_file =st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data=bytes_data.decode("utf-8")
    # st.write(data)
    df=preprocessor.process(data)
    # st.dataframe(df)
    user_list=df['user'].unique().tolist()
    # user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0,'Overall')

    selected_user=st.sidebar.selectbox('Choose a user',user_list)

    if st.sidebar.button('Show Analysis'):
        num_messages,words,num_media_messages,selected_user_messages,num_links=helper.fetch_stats(selected_user,df)

        st.title('Top Statistics')

        col1,col2,col3,col4=st.columns(4)
        with col1:
            st.title(num_messages)
            st.subheader("Total Messages")
        with col2:
            st.title(words)
            st.subheader("Total Words")
        with col3:
            st.title(num_media_messages)
            st.subheader("Total Media Messages")
        with col4:
            st.title(num_links)
            st.subheader("Total Url Shared")

        st.title('Monthly Timeline')
        timeline=helper.monthly_timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(timeline['time'],timeline['Message'])
        plt.xticks(rotation=90)
        st.pyplot(fig)

        st.title('Daily Timeline')
        daily_timeline=helper.daily_timeline(selected_user,df)
        fig, ax = plt.subplots()
        ax.plot(daily_timeline['only_date'],daily_timeline['Message'],color='red')
        plt.xticks(rotation=90)
        st.pyplot(fig)

        st.title(' Activity map')
        col1,col2=st.columns(2)
        with col1:
            st.subheader('Most Active Day')
            most_active_day=helper.week_activity_map(selected_user,df)
            fig,ax=plt.subplots()
            ax.bar(most_active_day.index,most_active_day.values,color='pink')
            plt.xticks(rotation=90)
            st.pyplot(fig)
        with col2:
            st.subheader('Most Active Month')
            most_active_month=helper.month_activity_map(selected_user,df)
            fig,ax=plt.subplots()
            ax.bar(most_active_month.index,most_active_month.values,color='violet')
            plt.xticks(rotation=90)
            st.pyplot(fig)

        st.title('Most Active Time in a Week')
        activity_heatmap=helper.activity_heat_map(selected_user,df)
        fig,ax=plt.subplots()
        ax=sns.heatmap(activity_heatmap)
        st.pyplot(fig)


        if selected_user!='Overall':
            st.dataframe(selected_user_messages)

        if selected_user=='Overall':
            temp_df=df[df['user']!='group_notification']
            x,new_df=helper.most_busy_users(temp_df)
            fig,ax=plt.subplots()

            col1,col2=st.columns(2)
            with col1:
                 st.title('Most Busy Users')
                 ax.bar(x.index,x.values)
                 plt.xticks(rotation='vertical')
                 st.pyplot(fig)
            with col2:
                st.dataframe(new_df)
        df_wc=helper.create_Word_cloud(selected_user,df)
        fig,ax=plt.subplots()
        ax.imshow(df_wc)
        st.title('Word Cloud')
        st.pyplot(fig)

    most_common_words_df=helper.most_common_words(selected_user,df)

    fig,ax=plt.subplots()
    ax.barh(most_common_words_df[0],most_common_words_df[1])
    plt.xticks(rotation='vertical')
    st.title('Most Common Words')
    st.pyplot(fig)

    emojis_df=helper.emoji_helper(selected_user, df)

    st.title('Emoji Analysis')
    col1,col2=st.columns(2)
    with col1:
        st.dataframe(emojis_df)
    with col2:
        fig,ax=plt.subplots()
        ax.pie(emojis_df[1],labels=emojis_df[0],autopct='%.2f')
        st.pyplot(fig)
