export const Capacitor={isNativePlatform:()=>true};
const L={};const M=window.__M=window.__M||{ad:'ok',load:'ok',owned:false,calls:[]};
const fire=(n,d)=>(L[n]||[]).forEach(f=>f(d));
const tx=()=>({productIdentifier:'remove_ads',purchaseState:'1'});
const A={requestConsentInfo:async()=>({status:'NOT_REQUIRED',canRequestAds:true,privacyOptionsRequirementStatus:'NOT_REQUIRED'}),initialize:async()=>{},
prepareRewardVideoAd:async()=>{M.calls.push('load');if(M.load!=='ok')throw new Error('nofill')},
addListener:async(n,f)=>{(L[n]=L[n]||[]).push(f);return{remove(){L[n]=L[n].filter(x=>x!==f)}}},
showRewardVideoAd:()=>{M.calls.push('show');setTimeout(()=>{if(M.ad==='ok')fire('onRewardedVideoAdReward',{});fire('onRewardedVideoAdDismissed')},200);return new Promise(()=>{})},
getPurchases:async()=>({purchases:M.owned?[tx()]:[]}),getProduct:async()=>({product:{priceString:'₩2,900'}}),
purchaseProduct:async()=>{if(M.buy==='cancel'){const e=new Error('x');e.code='USER_CANCELED';throw e}M.owned=true;return tx()}};
export const registerPlugin=()=>A;
