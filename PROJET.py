#!/usr/bin/env python
# coding: utf-8

# In[26]:


import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("survey.csv")
# Forcer l'affichage de TOUTES les colonnes
pd.set_option('display.max_columns', None)
st.title("Mental Health in Tech Survey Analysis")

st.write(df.head())
st.write(df.shape)


# In[ ]:





# In[27]:





# In[28]:


st.write("Types de données dans le DataFrame :")
st.write(df.dtypes)


# In[29]:


# Convertir la colonne "Timestamp" en format datetime 
df["Timestamp"]=pd.to_datetime(df["Timestamp"])



# In[30]:


st.write("Nombre de valeurs manquantes par colonne :")


st.write(df.isnull().sum()) 


# In[31]:


df["self_employed"]=df["self_employed"].fillna(df["self_employed"].mode()[0])
df["work_interfere"]=df["work_interfere"].fillna(df["work_interfere"].mode()[0])


# In[32]:


df.drop(columns=["comments"], inplace=True)#colonne contient 87% de NaN n'est pas utile pour notre analyse
df.drop(columns=["state"], inplace=True)



# In[33]:


df.duplicated().sum()


# In[34]:


st.write("Statistiques descriptives ")


st.write(df.describe(include=["object"]))


# In[35]:


#df["Age"].min(),df["Age"].max()#il y a des valeurs aberrantes dans la colonne "Age" (moins de 18 ans et plus de 100 ans) que nous allons supprimer


# In[36]:


df=df[(df["Age"]>=18)&(df["Age"]<=100)]
#df["Age"].min(),df["Age"].max() sert a tesetr que les valeurs aberrantes ont été supprimées et que l'âge minimum est de 18 ans et l'âge maximum est de 100 ans


# In[37]:


df["Gender"].value_counts()#il y a des valeurs aberrantes dans la colonne


# In[38]:


male   = ['male','m','Male','man','cis male','cis man','mal','make','malr',
          'maile','mail','msle','male-ish','male (cis)','male ','M','Make','Cis Male','Man','Male-ish','something kinda male? ','Mal','Male (CIS) ','Malr','Cis Man']

df.loc[df["Gender"].isin(male), "Gender"] = "Male"
df.loc[~df["Gender"].isin(male), "Gender"] = "Female"
df["Gender"].value_counts()
st.write("après nettoyage de la dataframe :")
st.write(df.head())



# In[39]:


st.write("Taux de recours au traitement :")


counts = df["treatment"].value_counts()
labels = ["A consulté (Yes)", "N'a pas consulté (No)"]

fig, ax = plt.subplots()
ax.pie(counts, labels=labels, autopct="%1.1f%%")
ax.set_title("Taux de recours au traitement")

st.pyplot(fig)


# In[40]:


#le profil démographique des répondants du dataset
st.write("Distribution d'âge des répondants :")
fig, ax = plt.subplots()
ax.hist(df["Age"], rwidth=1.5, edgecolor="black")
ax.set_xlabel("Age")
ax.set_ylabel("nombre de répondants")
ax.set_title("histogramme de la distribution d'âge des répondants")
st.pyplot(fig)


# In[41]:

st.write("Top 10 des pays d'origine des répondants :")
top10 = df["Country"].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10, 5))#ajuster la taille de la figure pour que les étiquettes soient lisibles
ax.barh(top10.index[::-1], top10.values[::-1])#inverser l'ordre pour que le pays avec le plus de répondants soit en haut
ax.set_xlabel("Nombre de répondants")
ax.set_title("Répartition par pays — Top 10")
st.pyplot(fig)


# In[42]:


st.write("Quel genre a le plus recours au traitement :")
#savoir quel genre a le plus recours au traitement
df2=df[df["treatment"]=="Yes"]
df_n=df2["Gender"].value_counts()
fig, ax = plt.subplots()
ax.pie(df_n, labels=df_n.index, autopct="%1.1f%%")
ax.set_title("Répartition par genre pour le traitement")

st.pyplot(fig)


# In[43]:


#Impact des Troubles Mentaux sur le Travail
st.write("Impact des troubles mentaux sur le travail :")
counts=df["work_interfere"].value_counts()  
fig, ax = plt.subplots()

ax.bar(counts.index, counts.values)

ax.set_xlabel("Fréquence d'interférence du travail")
ax.set_ylabel("Nombre de répondants")
ax.set_title("Fréquence d'interférence du travail avec la santé mentale")
ax.set_xticklabels(counts.index, rotation=0, ha="right")

st.pyplot(fig)


# In[44]:



#Influence des Antécédents Familiaux sur la Recherche de Traitement
st.write("Influence des antécédents familiaux sur la recherche de traitement :")
ct = pd.crosstab(df["family_history"], df["treatment"]) 
fig, ax = plt.subplots()
ct.plot(kind="bar", ax=ax)
ax.set_title("Influence des antécédents familiaux sur la recherche de traitement")
ax.set_ylabel("Nombre de répondants")
ax.set_xlabel("Antécédents familiaux")
ax.tick_params(axis='x', rotation=0)

st.pyplot(fig)



# In[45]:



#possibilité de discuter de la santé mentale avec les collègues
st.write("Possibilité de discuter de la santé mentale avec les collègues :")
df3=df["coworkers"].value_counts()
fig, ax = plt.subplots()

ax.pie(df3,labels=df3.index,autopct="%1.1f%%",startangle=90)
ax.set_title("Discussion de la santé mentale avec les collègues")
ax.axis("equal")  # pour un cercle parfait

st.pyplot(fig)



# In[46]:

st.write("Impact de l'observation sur la peur individuelle :")
import seaborn as sns
fig, ax = plt.subplots()

sns.countplot(data=df,x='obs_consequence',hue='mental_health_consequence',ax=ax)
ax.set_title("Impact de l'observation sur la peur individuelle")
ax.set_xlabel("A déjà observé des conséquences négatives pour des collègues")
ax.set_ylabel("Nombre de répondants")
ax.legend(title="Peur de conséquences pour soi-même")
st.pyplot(fig)


# In[47]:

st.write("Connaissance des options de soins lorsque les benefits sont disponibles :")
df_gap=df[df["benefits"]=="Yes"]
df_d=df_gap["care_options"].value_counts()
fig, ax = plt.subplots()

ax.pie(df_d,labels=df_d.index,autopct="%1.1f%%",startangle=90)

ax.set_title("Connaissance des options de soins quand benefits = Yes")
ax.axis("equal")

st.pyplot(fig)

# afficher les valeurs
st.write("Détails :")
st.write(df_d)


# In[48]:




