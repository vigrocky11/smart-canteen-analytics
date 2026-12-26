import pandas as pd,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
d=pd.read_excel('Smart_Canteen_Food_Waste_Dataset.xlsx',sheet_name='Canteen_Data').sort_values(['Food_Item','Date'])
g=d.groupby('Food_Item').Sold_Qty
d['lag1']=g.shift(1); d['avg7']=g.transform(lambda s:s.shift(1).rolling(7,min_periods=1).mean()); d['dow']=d.Date.dt.dayofweek; d['item']=d.Food_Item.astype('category').cat.codes
F=['item','dow','lag1','avg7']; m=d.dropna(subset=F)
cut=sorted(m.Date.unique())[-14]; tr,te=m[m.Date<cut],m[m.Date>=cut]
new=lambda:RandomForestRegressor(n_estimators=300,min_samples_leaf=4,random_state=42)
mae=np.abs(new().fit(tr[F],tr.Sold_Qty).predict(te[F])-te.Sold_Qty).mean(); base=np.abs(te.avg7-te.Sold_Qty).mean()
rf=new().fit(m[F],m.Sold_Qty); nxt=d.Date.max()+pd.Timedelta(days=1)
rows=[{'item':x.item.iloc[0],'dow':nxt.dayofweek,'lag1':x.Sold_Qty.iloc[-1],'avg7':x.Sold_Qty.tail(7).mean(),'Food_Item':k} for k,x in d.groupby('Food_Item')]
r=pd.DataFrame(rows); r['Predicted_Demand']=rf.predict(r[F]).round().astype(int); r['Recommended_Preparation']=np.ceil(r.Predicted_Demand*1.05).astype(int)
r['Forecast_Date']=nxt.date(); r=r[['Forecast_Date','Food_Item','Predicted_Demand','Recommended_Preparation']].sort_values('Predicted_Demand',ascending=False)
r.to_csv('demand_forecast.csv',index=False)
print(r.to_string(index=False),'\nMAE',mae,'baseline',base,'days',d.Date.nunique())
fig,ax=plt.subplots(figsize=(10.7,6.4),dpi=150); y=np.arange(len(r))
ax.barh(y-.2,r.Predicted_Demand,.4,color='#6C3FD1',label='Predicted demand'); ax.barh(y+.2,r.Recommended_Preparation,.4,color='#0F9D94',label='Recommended preparation (+5%)')
for i,(a,b) in enumerate(zip(r.Predicted_Demand,r.Recommended_Preparation)): ax.text(b+1,i+.2,f'{a} → {b}',va='center',fontsize=8)
ax.set_yticks(y,r.Food_Item); ax.invert_yaxis(); ax.spines[['top','right']].set_visible(False); ax.legend(loc='lower right')
ax.set_title(f'Random Forest forecast for {nxt:%d %b %Y} (snapshot)\nTest error: {mae:.1f} portions per item per day; 7-day average: {base:.1f}',fontsize=11)
plt.tight_layout(); plt.savefig('forecast.png')
