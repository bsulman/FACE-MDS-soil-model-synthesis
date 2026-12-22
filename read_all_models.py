from cmath import nan
import tarfile
import glob
import os
import pandas
import matplotlib.pyplot as plt
import numpy
from plot_models import obs_SOC,modelnames,mod_colors,models as mods

models=glob.glob('../Data/FACEMDS_Phase2_models/*.tar.gz')
sites=['ORNL','DUKE','RHIN','KSCO','PHAC']#,'NDFF']

with tarfile.open('../Data/FACEMDS_Phase2_models/GDAY.tar.gz','r') as f:
    x=f.extractfile('GDAY/160729/D1GDAYDUKESUAMB.csv')
    lines=x.readlines()[1:4]
GDAY_key=pandas.DataFrame(data={'longname':str(lines[0]).split(','),'units':str(lines[1]).split(',')},index=str(lines[2]).split(','))

# Daycent only has annual data
# GDAY includes rows with long names and units
# Most of the daily data is spinup simulations? Ask Anthony about it
def read_dailydata(verbose=False):
    dailydata={}
    for mod in models:
        modname=os.path.basename(mod).strip('.tar.gz')
        # alldata[modname]={}
        with tarfile.open(mod,'r') as f:
            names=f.getnames()
            nread=0
            for name in names:
                # Extract daily datasets
                colnames=None
                skiprows=None
                if os.path.split(name)[1].startswith('D'):
                    if verbose:
                        print(name)
                    if name == 'ORCH/150804/D1ORCHNDFFSUELE.csv':
                        delim='\t'
                    elif modname == 'ORCH':
                        delim=';'
                    else:
                        delim=None
                    if modname == 'GDAY' and 'NDFF' not in name and 'PHAC' not in name:
                        header=3
                    elif modname == 'GDAY':
                        colnames='YEAR,DOY,CO2,PPT,PAR,AT,ST,VPD,SW,NDEP,NEP,GPP,NPP,CEX,CVOC,RECO,RAUTO,RLEAF,RWOOD,RROOT,RGROW,RHET,RSOIL,ET,T,ES,EC,RO,DRAIN,LE,SH,CL,CW,CCR,CFR,TNC,CFLIT,CFLITA,CFLITB,CCLITB,CSOIL,GL,GW,GCR,GR,GREPR,CLLFALL,CCRLIN,CFRLIN,CWIN,LAI,LMA,NCON,NCAN,NWOOD,NCR,NFR,NSTOR,NLIT,NRLIT,NDW,NSOIL,NPOOLM,NPOOLO,NFIX,NLITIN,NWLIN,NCRLIN,NFRLIN,NUP,NGMIN,NMIN,NVOL,NLEACH,NGL,NGW,NGCR,NGR,APARd,GCd,GAd,GBd,Betad,NLRETRANS,NWRETRANS,NCRRETRANS,NFRRETRANS,CTOACTIVE,CTOSLOW,CTOPASSIVE,CACTIVETOSLOW,CACTIVETOPASSIVE,CSLOWTOACTIVE,CSLOWTOPASSIVE,CPASSIVETOACTIVE,CACTIVE,CSLOW,CPASSIVE,CO2SLITSURF,CO2SLITSOIL,CO2MLITSURF,CO2MLITSOIL,CO2FSOM,CO2SSOM,CO2PSOM,TFACSOM,REXC,REXN,CO2X,FACTIVE,RTSLOW,REXCUE,CSLO,NSLO,CACT,NACT'.split(',')
                        header=None
                        skiprows=3
                    else:
                        header=0
                    simname=os.path.basename(name)[2:].strip('.csv')
                    dailydata[simname]=pandas.read_csv(f.extractfile(name),delimiter=delim,header=header,names=colnames,skiprows=skiprows,
                                                       na_values=[-9999,-9999.9,'NA','************ ','Inf ','NaN ']+[f'{x:d},00E-04' for x in range(10)]+[f'-{x:d},00E-04' for x in range(10)],skipinitialspace=True,dtype=float)
                    dailydata[simname].columns=dailydata[simname].columns.str.strip()
                    if len(dailydata[simname].columns) <= 1:
                        print(f.extractfile(name).readline())
                        raise RuntimeError('Problem converting file')
                    nread += 1
            if verbose:
                print(f'{nread} files read for {modname}')
    return dailydata

def read_annualdata(verbose=False):
    annualdata={}
    for mod in models:
        modname=os.path.basename(mod).strip('.tar.gz')
        # alldata[modname]={}
        with tarfile.open(mod,'r') as f:
            names=f.getnames()
            nread=0
            for name in names:
                # Extract daily datasets
                if os.path.split(name)[1].startswith('A'):
                    if verbose:
                        print(name)

                    delim=None
                    header=0
                    
                    simname=os.path.basename(name)[2:].strip('.csv')
                    annualdata[simname]=pandas.read_csv(f.extractfile(name),delimiter=delim,header=header,skipinitialspace=True,na_values=['NA'],dtype=float)
                    annualdata[simname].columns=annualdata[simname].columns.str.strip()
                    if len(annualdata[simname].columns) <= 1:
                        print(f.extractfile(name).readline())
                        raise RuntimeError('Problem converting file')
                    nread += 1
            if verbose:
                print(f'{nread} files read for {modname}')
    return annualdata

def save_all_figs(figdir,fmt='png'):
    for f in plt.get_figlabels():
        print(figdir+'/'+f+'.'+fmt)
        plt.figure(f).savefig(figdir+'/'+f+'.'+fmt)


annualdata=read_annualdata(True)
dailydata=read_dailydata(True)
dailydata['JULEORNLSUAMB']=dailydata['JULEORNLSUAMB_BT']
dailydata['JULEORNLSUELE']=dailydata['JULEORNLSUELE_BT']
dailydata['JULEDUKESUAMB']=dailydata['JULEDUKESUAMB_NT']
dailydata['JULEDUKESUELE']=dailydata['JULEDUKESUELE_NT']
dailydata['JULEKSCOSUAMB']=dailydata['JULEKSCOSUAMB_BT']
dailydata['JULEKSCOSUELE']=dailydata['JULEKSCOSUELE_BT']
dailydata['JULERHINSUAMB']=dailydata['JULERHINSUAMB_BT']
dailydata['JULERHINSUELE']=dailydata['JULERHINSUELE_BT']
# Treating PHAC as 50/50 C3-C4 based on protocol
dailydata['JULEPHACSUAMB']=(dailydata['JULEPHACSUAMB_C3']+dailydata['JULEPHACSUAMB_C4'])/2
dailydata['JULEPHACSUELE']=(dailydata['JULEPHACSUELE_C3']+dailydata['JULEPHACSUELE_C4'])/2
# Protocol says NDFF is 1.6% C4 grass, 16% shrub. Not sure what we should do for bare ground?
dailydata['JULENDFFSUAMB']=(dailydata['JULENDFFSUAMB_C4']*1.6+dailydata['JULEPHACSUAMB_C4']*16)/(1.6+16)
dailydata['JULENDFFSUELE']=(dailydata['JULENDFFSUELE_C4']*1.6+dailydata['JULEPHACSUELE_C4']*16)/(1.6+16)


model_soilpools={ # Should I include litter?
    'GDAY':['CACTIVE','CSLOW','CPASSIVE'],
    'ORCH':['CFSOM','CSSOM','CPSOM'], # Presumably fast, slow, passive. Only in daily steady state data, not transient
    'CLM4':['SOIL1C','SOIL2C','SOIL3C','SOIL4C'],
    'CLM5':['SOIL1C','SOIL2C','SOIL3C'], # CLM5 repeats SOIL3 and SOIL4 as the same value and based on CSOIL one should be almost zero
    'SDVM':['c03','c07','c08','c04','c01','c05','c02','c06'],#['c03','c07','c08'], # soil microbe, slow, passive
    'JULE':['DPM_C','RPM_C','bio_C','hum_C'], # Looks like JULES only saved the different soil pools in the daily steady state outputs, not transient output
    'DAYC':['CFSOM','CSSOM','CPSOM'],
    'CABL':['CFSOM','CSSOM','CPSOM'],
    'OCNX':['CACT','CSLO'],# Accounts for about 35% of CSOIL #['CFSOM','CSSOM','CPSOM'], # Don't seem correct
    # 'TECO': No daily data and no soil pools in annual
    # Ditto for ISAM
    'LPJG':['CACT','CSLO'], # Only account for about 5% of CSOIL
}

def pool_comp(mod,site='ORNL',treatment='AMB',pools=None,dataset=annualdata):
    if mod+site+treatment not in dataset:
        print(f'{mod+site+treatment} not found')
        return None
    elif 'CSOIL' not in dataset[mod+site+treatment]:
        print('CSOIL not in dataset for '+mod+site+treatment)
        return None
    else:
        df=pandas.DataFrame(dataset[mod+site+treatment]["CSOIL"],index=dataset[mod+site+treatment].index)
        
    if pools is None:
        pools=model_soilpools[mod]
    
    if pools[0] in dataset[mod+site+treatment]:
        for pool in pools:
            df[pool]=dataset[mod+site+treatment][pool]
        df['poolsum']=dataset[mod+site+treatment][pools].sum(axis=1)
        df['diff']=df['poolsum']-df['CSOIL']
        df['percent']=100*df['poolsum']/df['CSOIL']
        return df

print('Annual (transient) data pool comp:')
for mod in model_soilpools.keys():
    df=pool_comp(mod)
    if df is not None:
        print(f'Model {mod} CSOIL = {df["CSOIL"].mean():8.1f}, Sum of pools = {df["poolsum"].mean():8.1f}, diff = {df["diff"].mean():8.1f}, percent = {df["percent"].mean():5.1f}')

print('Daily (steady state) data pool comp:')
for mod in model_soilpools.keys():
    df=pool_comp(mod,treatment='SUAMB',dataset=dailydata)
    if df is not None:
        print(f'Model {mod} CSOIL = {df["CSOIL"].mean():8.1f}, Sum of pools = {df["poolsum"].mean():8.1f}, diff = {df["diff"].mean():8.1f}, percent = {df["percent"].mean():5.1f}')


pool_longnames={'c03':'Microbe','c07':'Slow','c08':'Passive','c01':'Structural surf litter','c04':'Surf microbe',
                'c05':'Metabolic surf litter','c02':'Structural root litter','c06':'Metabolic root litter',
                'CFSOM':'Fast','CSSOM':'Slow','CPSOM':'Passive',
                'CACT':'Active','CSLO':'Slow',
                'CFLIT':'Fine litter','CCLITB':'BG coarse litter',
                'CPASSIVE':"Passive",'CACTIVE':'Active','CSLOW':'Slow',
                'NCAN':'Leaf N','NWOOD':'Wood N','NCR':'Coarse root N','NFR':'Fine root N','NSTOR':'Storage N','NLIT':'Aboveground litter N',
                'NRLIT':'Belowground litter N','NDW':'Deadwood N','NSOIL':'Soil N'}

def plot_mod(modname,dataset=annualdata):
    pools=model_soilpools[modname]

    f,a=plt.subplots(nrows=len(pools),clear=True,num=modname)
    for site in sites:
        if modname+site+'AMB' in dataset:
            amb=dataset[modname+site+'AMB']
        else:
            print(f"{modname+site+'AMB'} not found in dataset")
            continue
        if modname+site+'ELE' in dataset:
            ele=dataset[modname+site+'ELE']
        else:
            print(f"{modname+site+'ELE'} not found in dataset")
            continue
        for p in pools:
            if p in ele:
                a[pools.index(p)].plot(amb['YEAR']-amb['YEAR'].iloc[0],ele[p]-amb[p],label=site)
            else:
                print(f'Pool {p} not found for model {modname}')
                return

    for p in pools:
        a[pools.index(p)].set(xlabel='Years',ylabel='C pool difference\n(ELE - AMB)\n[g C m$^{-2}$]',title=pool_longnames.get(p,p))
    a[0].legend()

def plot_mod_stacked(modname, litterpools=True):
    from matplotlib.colors import LogNorm
    pools=model_soilpools[modname]
    dataset=annualdata
    if litterpools:
        pools=['CFLIT','CCLITB']+pools

    f,a=plt.subplots(nrows=2,ncols=3,clear=True,num=modname+' by site',figsize=(10,5))
    cmap=plt.get_cmap('viridis')
    norm=LogNorm(vmin=1e-8,vmax=1e-1)
    for site in sites:
        if modname+site+'AMB' in dataset:
            amb=dataset[modname+site+'AMB']
        else:
            print(f"{modname+site+'AMB'} not found in dataset")
            continue
        if modname+site+'ELE' in dataset:
            ele=dataset[modname+site+'ELE']
        else:
            print(f"{modname+site+'ELE'} not found in dataset")
            continue
        baseline=numpy.zeros(len(amb['YEAR']))
        negbaseline=numpy.zeros(len(amb['YEAR']))
        ax=a.ravel()[sites.index(site)]
        baseline_SU=0.0
        bar_x=max(amb['YEAR'].max(),obs_SOC[site]['year'].max())+2
        for p in reversed(pools):
            x=None
            if modname=='SDVM':
                d=dailydata[modname+site+'SUAMB']
                if p=='c01':
                    x=d['f03']+d['f04']
                elif p=='c05':
                    x=d['f05']
                elif p=='c02':
                    x=d['f09']+d['f10']
                elif p=='c06':
                    x=d['f11']
                elif p=='c04':
                    x=d['f06']
                elif p=='c03':
                    x=d['f12']
                elif p=='c07':
                    x=d['f13']
                elif p=='c08':
                    x=d['f14']
            elif modname+site+'SUAMB' in dailydata and p in dailydata[modname+site+'SUAMB'] and 'CO2'+p[1:] in dailydata[modname+site+'SUAMB']:
                x=dailydata[modname+site+'SUAMB']['CO2'+p[1:]]
                if x.dtype=='O': # Problem with some data being in text format 
                    x=x.str.replace(',','.').astype(float)
            elif modname+site+'SUAMB' in dailydata and p in dailydata[modname+site+'SUAMB'] and p[:-1]+'_HR' in dailydata[modname+site+'SUAMB']:
                x=dailydata[modname+site+'SUAMB'][p[:-1]+'_HR']

            if x is None:
                c='C%d'%pools.index(p)
            else:
                c=cmap(norm((x.mask(x<0)/dailydata[modname+site+'SUAMB'][p].mask(dailydata[modname+site+'SUAMB'][p]<1e-4)).mean()))
            if p in ele and ele[p].dtype!='O':
                h=ax.fill_between(amb['YEAR'],baseline,baseline+numpy.where(ele[p]-amb[p]>0,ele[p]-amb[p],0),edgecolor='None',facecolor=c)
                baseline=baseline+numpy.where(ele[p]-amb[p]>0,ele[p]-amb[p],0)
                ax.fill_between(amb['YEAR'],negbaseline+numpy.where(ele[p]-amb[p]<=0,ele[p]-amb[p],0),negbaseline,color=c,edgecolor='None')
                negbaseline=negbaseline+numpy.where(ele[p]-amb[p]<=0,ele[p]-amb[p],0)
                if not (modname+site+'SUAMB' in dailydata and p in dailydata[modname+site+'SUAMB'] and p in dailydata[modname+site+'SUELE']):
                    h.set_label(pool_longnames.get(p,p))

            else:
                print(f'Pool {p} not found for model {modname}')
                # return
            if modname+site+'SUAMB' in dailydata and p in dailydata[modname+site+'SUAMB'] and p in dailydata[modname+site+'SUELE']:
                ax.bar(bar_x,dailydata[modname+site+'SUELE'][p].mean()-dailydata[modname+site+'SUAMB'][p].mean(),width=1.0,bottom=baseline_SU,color=c,label=pool_longnames.get(p,p))
                baseline_SU=baseline_SU+dailydata[modname+site+'SUELE'][p].mean()-dailydata[modname+site+'SUAMB'][p].mean()
        
        ax.plot(amb['YEAR'],ele['CSOIL']-amb['CSOIL'],'k--',label='Total soil C')
        if modname+site+'SUAMB' in dailydata and 'CSOIL' in dailydata[modname+site+'SUAMB']:
            ax.bar(bar_x,(dailydata[modname+site+'SUELE']['CSOIL']-dailydata[modname+site+'SUAMB']['CSOIL']).mean(),facecolor='None',edgecolor='k',label='Equilibrium total soil C')
        if 'err_elev' in obs_SOC[site] and obs_SOC[site]['err_elev'].any():
            ax.errorbar(obs_SOC[site]['year'],(obs_SOC[site]['data_elev']-obs_SOC[site]['data_amb'])*1e3,
                        yerr=(obs_SOC[site]['err_elev']**2+obs_SOC[site]['err_amb']**2)**0.5*1e3,
                        c='k',marker='o',linestyle='None')
            if(obs_SOC[site]['year'].min()<=amb['YEAR'].min()):
                ax.errorbar(obs_SOC[site]['year'],(obs_SOC[site]['data_elev']-obs_SOC[site]['data_elev'].loc[0]-(obs_SOC[site]['data_amb']-obs_SOC[site]['data_amb'].loc[0]))*1e3,
                            yerr=(obs_SOC[site]['err_elev']**2+obs_SOC[site]['err_amb']**2)**0.5*1e3,
                            c='k',marker='o',markerfacecolor='w',linestyle='None')
        else:
            ax.plot(obs_SOC[site]['year'],(obs_SOC[site]['data_elev']-obs_SOC[site]['data_amb'])*1e3,'ko')
            if(obs_SOC[site]['year'].min()<=amb['YEAR'].min()):
                ax.plot(obs_SOC[site]['year'],(obs_SOC[site]['data_elev']-obs_SOC[site]['data_elev'].loc[0]\
                        -(obs_SOC[site]['data_amb']-obs_SOC[site]['data_amb'].loc[0]))*1e3,
                        marker='o',mec='k',mfc='w',ls='None')
    
        ax.set(xlabel='Years',ylabel='C pool difference\n(ELE - AMB)\n[g C m$^{-2}$]',title=site)
        ax.axhline(0.0,c='k',lw=0.5,ls=':')

    cb=plt.colorbar(ax=a,mappable=plt.cm.ScalarMappable(cmap=cmap,norm=norm))
    cb.set_label('Pool mean decomposition rate (day$^{-1}$)')

    a.ravel()[0].legend(loc=(0,1.3),ncol=1)

def plot_mod_bars(modname, site, pools=None, litterpools=True, diff_ax=None, pool_ax=None, title=None, plot_CSOIL=True, element='C'):
    if pools is None:
        pools=model_soilpools[modname]
    dataset=annualdata
    if litterpools:
        pools=['CFLIT','CCLITB']+pools

    # if a is None:
    #     f,a=plt.subplots(nrows=2,ncols=6,clear=True,num=modname+' by site bar',figsize=(10,5))
    cmap=plt.get_cmap('viridis')

    if modname+site+'AMB' in dataset:
        amb=dataset[modname+site+'AMB']
    else:
        print(f"{modname+site+'AMB'} not found in dataset")
        # continue
        return
    if modname+site+'ELE' in dataset:
        ele=dataset[modname+site+'ELE']
    else:
        print(f"{modname+site+'ELE'} not found in dataset")
        # continue
        return
    baseline=0.0
    negbaseline=0.0
    baseline2=0.0
    baseline2amb=0.0
    ax=diff_ax
    ax2=pool_ax
    baseline_SU=0.0
    baseline_SU2=0.0
    baseline_SU2ELE=0.0
    amb_x=1.0
    ele_x=2.0
    suamb_x=3.2
    suele_x=4.2
    if title is None:
        if ax2 is not None:
            ax2.set_title(site)
    else:
        if ax is not None:
            ax.set_title(title)
    for p in reversed(pools):
        c='C%d'%pools.index(p)
        if modname+site+'SUAMB' in dailydata and p in dailydata[modname+site+'SUAMB'] and p in dailydata[modname+site+'SUELE']:
            if ax is not None:
                ax.bar(suele_x,dailydata[modname+site+'SUELE'][p].mean()/1000-dailydata[modname+site+'SUAMB'][p].mean()/1000,width=1.0,bottom=baseline_SU,color=c,label=pool_longnames.get(p,p))
                baseline_SU=baseline_SU+dailydata[modname+site+'SUELE'][p].mean()/1000-dailydata[modname+site+'SUAMB'][p].mean()/1000
            if ax2 is not None:
                ax2.bar(suamb_x,dailydata[modname+site+'SUAMB'][p].mean()/1000,width=1.0,bottom=baseline_SU2,color=c,label=pool_longnames.get(p,p))
                baseline_SU2=baseline_SU2+dailydata[modname+site+'SUAMB'][p].mean()/1000
                ax2.bar(suele_x,dailydata[modname+site+'SUELE'][p].mean()/1000,width=1.0,bottom=baseline_SU2ELE,color=c)
                baseline_SU2ELE=baseline_SU2ELE+dailydata[modname+site+'SUELE'][p].mean()/1000
        if p in ele and ele[p].dtype!='O':
            Cdiff=(ele[p]-amb[p]).iloc[-1]/1000
            if ax is not None:
                if Cdiff>0:
                    ax.bar(ele_x,Cdiff,bottom=baseline,edgecolor='None',facecolor=c,width=1.0)
                    baseline=baseline+Cdiff
                else:
                    ax.bar(ele_x,Cdiff,bottom=negbaseline,edgecolor='None',facecolor=c,width=1.0)
                    negbaseline=negbaseline+Cdiff
            if ax2 is not None:
                ax2.bar(ele_x,ele[p].iloc[-1]/1000,bottom=baseline2,edgecolor='None',facecolor=c,width=1.0)
                baseline2=baseline2+ele[p].iloc[-1]/1000
                ax2.bar(amb_x,amb[p].iloc[-1]/1000,bottom=baseline2amb,edgecolor='None',facecolor=c,width=1.0)
                baseline2amb=baseline2amb+amb[p].iloc[-1]/1000

    if modname+site+'SUAMB' in dailydata and 'CSOIL' in dailydata[modname+site+'SUELE'] and plot_CSOIL:
        if ax is not None:
            ax.bar(suele_x,(dailydata[modname+site+'SUELE']['CSOIL']-dailydata[modname+site+'SUAMB']['CSOIL']).mean()/1000,facecolor='None',edgecolor='k',label='Total soil C',width=1.0)
        if ax2 is not None:
            ax2.bar(suele_x,dailydata[modname+site+'SUELE']['CSOIL'].mean()/1000,facecolor='None',edgecolor='k',width=1.0)
            ax2.bar(suamb_x,dailydata[modname+site+'SUAMB']['CSOIL'].mean()/1000,facecolor='None',edgecolor='k',width=1.0)

    if 'CSOIL' in ele and plot_CSOIL:
        if ax is not None:
            ax.bar(ele_x,(ele['CSOIL']-amb['CSOIL']).iloc[-1]/1000,facecolor='None',edgecolor='k',width=1.0)
        if ax2 is not None:
            ax2.bar(ele_x,ele['CSOIL'].iloc[-1]/1000,facecolor='None',edgecolor='k',width=1.0)
            ax2.bar(amb_x,amb['CSOIL'].iloc[-1]/1000,facecolor='None',edgecolor='k',width=1.0)

    if ax is not None:
        ax.set(ylabel=element+' pool difference\n[kg '+element+' m$^{-2}$]')
        ax.set_xticks([ele_x,suele_x])
        ax.set_xticklabels(['Transient','Steady\nstate'],rotation=0)

    if ax2 is not None:
        ax2.set(ylabel=element+' pools\n[kg '+element+' m$^{-2}$]')
        ax2.set_xticks([amb_x,ele_x,suamb_x,suele_x])
        ax2.set_xticklabels(['Amb. trans.','Elev. trans.','Amb. steady','Elev. steady'],rotation=90)
            

def turnover_rate(modname,p,site='ORNL'):
    x=None
    if modname=='SDVM':
        d=dailydata[modname+site+'SUAMB']
        if p=='c01':
            x=d['f03']+d['f04']
        elif p=='c05':
            x=d['f05']
        elif p=='c02':
            x=d['f09']+d['f10']
        elif p=='c06':
            x=d['f11']
        elif p=='c04':
            x=d['f06']
        elif p=='c03':
            x=d['f12']
        elif p=='c07':
            x=d['f13']
        elif p=='c08':
            x=d['f14']
    elif modname=='GDAY':
        if p=='CACTIVE':
            x=dailydata[modname+site+'SUAMB']['CO2FSOM']
        elif p=='CSLOW':
            x=dailydata[modname+site+'SUAMB']['CO2SSOM']
        elif p=='CPASSIVE':
            x=dailydata[modname+site+'SUAMB']['CO2PSOM']
    elif modname+site+'SUAMB' in dailydata and p in dailydata[modname+site+'SUAMB'] and 'CO2'+p[1:] in dailydata[modname+site+'SUAMB']:
        x=dailydata[modname+site+'SUAMB']['CO2'+p[1:]]
        if x.dtype=='O': # Problem with some data being in text format 
            x=x.str.replace(',','.').astype(float)
    elif modname+site+'SUAMB' in dailydata and p in dailydata[modname+site+'SUAMB'] and p[:-1]+'_HR' in dailydata[modname+site+'SUAMB']:
        x=dailydata[modname+site+'SUAMB'][p[:-1]+'_HR']

    if x is None:
        return None
    else:
        # Units should be 1/day
        return (x.mask(x<0)/dailydata[modname+site+'SUAMB'][p].mask(dailydata[modname+site+'SUAMB'][p]<1e-4)).mean()

for mod in model_soilpools.keys():
    # plot_mod_stacked(mod)
    f,a=plt.subplots(nrows=2,ncols=6,clear=True,num=mod+' by site bar',figsize=(10,5))
    for site in sites:
        plot_mod_bars(mod,site,pool_ax=a[0,sites.index(site)],diff_ax=a[1,sites.index(site)])

    a[1,0].legend()



good_mods=['CABL','CLM4','CLM5','SDVM','GDAY'] # DAYC looks ok for transient but didn't include steady state
site='ORNL'
f,a=plt.subplots(nrows=2,ncols=len(good_mods),clear=True,num='Models bars '+site,figsize=(13.4,6.3),constrained_layout=False)
f.set_layout_engine('compressed')
# f.get_layout_engine().set(rect=(0,0.15,1,0.85),hspace=0.4)
f.get_layout_engine().set(hspace=0.4)
for mod in good_mods:
    plot_mod_bars(mod,site,diff_ax=a[0,good_mods.index(mod)],title=modelnames[mod])
    l=a[0,good_mods.index(mod)].legend(loc='upper left',bbox_to_anchor=(-0.05,-0.2))
    l.set_in_layout(False)
    a[0,good_mods.index(mod)].set_ylim(0,5)

inset=a[0,good_mods.index('CLM4')].inset_axes([0.22,0.2,0.4,0.57])
plot_mod_bars('CLM4',site,diff_ax=inset)
inset.set(xticks=[],xlim=(1.34,2.7),ylabel='',ylim=(0,0.12))
inset.tick_params(axis='both',labelsize=8)
inset.set_title('Transient',fontsize='small')

inset=a[0,good_mods.index('CLM5')].inset_axes([0.22,0.2,0.4,0.6])
plot_mod_bars('CLM5',site,diff_ax=inset)
inset.set(xticks=[],xlim=(3.5,4.8),ylabel='',ylim=(0,20))
inset.tick_params(axis='both',labelsize=8)
inset.set_title('Steady',fontsize='small')

inset=a[0,good_mods.index('GDAY')].inset_axes([0.55,0.2,0.4,0.57])
plot_mod_bars('GDAY',site,diff_ax=inset)
inset.set(xticks=[],xlim=(3.5,4.8),ylabel='',ylim=(0,0.025))
inset.tick_params(axis='both',labelsize=8)
inset.set_title('Steady',fontsize='small')

inset=a[0,good_mods.index('SDVM')].inset_axes([0.22,0.2,0.4,0.57])
plot_mod_bars('SDVM',site,diff_ax=inset)
inset.set(xticks=[],xlim=(1.34,2.7),ylabel='',ylim=(0,0.07))
inset.tick_params(axis='both',labelsize=8)
inset.set_title('Transient',fontsize='small')
# a[0,good_mods.index('SDVM')].set_ylim(0,0.83)
# a[0,good_mods.index('SDVM')].set_ylim(0,6.7)

site='ORNL'
# f,a=plt.subplots(nrows=2,ncols=len(good_mods)-1,clear=True,num='Models N bars '+site,figsize=(11.8,6.1))
Npools=['NCAN','NWOOD','NCR','NFR','NSTOR','NLIT','NRLIT','NDW','NSOIL']
for mod in good_mods: # Maybe want to leave SDGVM out of this too
    if mod=='SDVM':
        a[1,good_mods.index(mod)].set_visible(False)
        continue
    plot_mod_bars(mod,site,pools=Npools,litterpools=False,plot_CSOIL=False,diff_ax=a[1,good_mods.index(mod)],title=modelnames[mod],element='N')
    a[1,good_mods.index(mod)].axhline(0.0,ls=':',c='k',lw=0.5)
# l=a[1,0].legend(loc='upper left',bbox_to_anchor=(-0.05,-0.2),ncol=2)
l=a[1,0].legend(loc='upper left',ncol=2)
l.set_in_layout(False)

inset=a[1,good_mods.index('CLM5')].inset_axes([0.22,0.2,0.4,0.6])
plot_mod_bars('CLM5',site,pools=Npools,litterpools=False,plot_CSOIL=False,diff_ax=inset)
inset.set(xticks=[],xlim=(3.5,4.8),ylabel='',ylim=(0,2.5))
inset.tick_params(axis='both',labelsize=8)
inset.set_title('Steady',fontsize='small')

inset=a[1,good_mods.index('GDAY')].inset_axes([0.25,0.2,0.7,0.6])
plot_mod_bars('GDAY',site,pools=Npools,litterpools=False,plot_CSOIL=False,diff_ax=inset)
inset.set(xticks=[],xlim=(1.3,4.8),ylabel='',ylim=(-0.0025,0.0035))
inset.tick_params(axis='both',labelsize=8)
inset.axhline(0.0,ls=':',c='k',lw=0.5)
# inset.set_title('Steady',fontsize='small')

a[1,0].set_ylim(-0.01,0.08)
a[1,1].set_ylim(-0.01,0.3)
a[1,2].set_ylim(-0.01,2.5)
a[1,3].set_ylim(-0.0025,0.0035)
for num in range(5):
    a[1,num].set_ylim(-0.01,0.3)
# a[1,4].set_ylim(-0.0025,0.0025)
# a[0,0].set_ylim(0,0.25)
# a[0,1].set_ylim(0,2.0)
# a[0,2].set_ylim(0,7)
# a[0,3].set_ylim(0,2.0)


for mod in model_soilpools.keys():
    pools=['CFLIT','CCLITB']+model_soilpools[mod]+['CSOIL']
    f,a=plt.subplots(ncols=min(len(pools),6),nrows=(len(pools)-1)//6+1,num=mod+' by pool',clear=True,figsize=(14,2.5*(len(pools)-1)//6+1),squeeze=False)
    for n,p in enumerate(pools):
        ax=numpy.ravel(a)[n]
        for sitenum,site in enumerate(sites):
            c='C%d'%sitenum
            if mod+site+'AMB' in annualdata:
                amb=annualdata[mod+site+'AMB']
            else:
                print(f"{mod+site+'AMB'} not found in dataset")
                continue
            if mod+site+'ELE' in annualdata:
                ele=annualdata[mod+site+'ELE']
            else:
                print(f"{mod+site+'ELE'} not found in dataset")
                continue

            if mod+site+'AMB' in annualdata and p in amb and amb[p].dtype!='O' and mod+site+'SUAMB' in dailydata and p in dailydata[mod+site+'SUAMB']:
                ax.plot((ele[p]-amb[p]).iloc[-1]/1000,dailydata[mod+site+'SUELE'][p].mean()/1000-dailydata[mod+site+'SUAMB'][p].mean()/1000,marker='o',color=c,label=site)

        ax.set(title=pool_longnames.get(p,p),xlabel='Transient change\n[kg C m$^{-2}$]',ylabel='Stead state change\n[kg C m$^{-2}$]')
        turnover=turnover_rate(mod,p)
        if turnover is not None and turnover>0:
            ax.text(0.1,0.9,f'Res. time: {1/turnover/365:1.2g} years',transform=ax.transAxes)
    a[0,0].legend()

turnovers=[]
for mod in model_soilpools.keys():
    pools=['CFLIT','CCLITB']+model_soilpools[mod]+['CSOIL']
    for n,p in enumerate(pools):
        for sitenum,site in enumerate(sites):
            turnover=turnover_rate(mod,p,site)
            if turnover is not None and turnover>0:
                turnovers.append([mod,p,site,1/turnover/365])
                print(f'Model {mod} pool {p} site {site} residence time = Res. time: {1/turnover/365:1.2g} years')
turnovers=pandas.DataFrame(turnovers,columns=['Model','Pool','Site','Residence time']).set_index(['Model','Pool','Site'])
turnover_stats=turnovers.groupby(['Model','Pool']).mean()
turnover_stats['SEM']=turnovers.groupby(['Model','Pool']).sem()
turnover_stats['Pool name']=[pool_longnames.get(p,p) for p in turnover_stats.index.get_level_values('Pool')]

f,ax=plt.subplots(clear=True,num='CSOIL for all models',squeeze=True)
allCsoils=pandas.DataFrame(columns=['Csoildiff_trans','Csoildiff_steady'],index=pandas.MultiIndex.from_product([model_soilpools.keys(),sites]).set_names(['Model','Site']),dtype=float)
# mods=list(model_soilpools.keys())
for modnum,mod in enumerate(mods):
        p='CSOIL'
        for sitenum,site in enumerate(sites):
            c='C%d'%modnum
            if mod+site+'AMB' in annualdata:
                amb=annualdata[mod+site+'AMB']
            else:
                print(f"{mod+site+'AMB'} not found in dataset")
                continue
            if mod+site+'ELE' in annualdata:
                ele=annualdata[mod+site+'ELE']
            else:
                print(f"{mod+site+'ELE'} not found in dataset")
                continue

            if mod+site+'AMB' in annualdata and p in amb and amb[p].dtype!='O' and mod+site+'SUAMB' in dailydata and p in dailydata[mod+site+'SUAMB']:
                l=ax.plot((ele[p]-amb[p]).iloc[-1]/1000,dailydata[mod+site+'SUELE'][p].mean()/1000-dailydata[mod+site+'SUAMB'][p].mean()/1000,marker='o',color=c)
                allCsoils.loc[mod,site]['Csoildiff_trans']=(ele[p]-amb[p]).iloc[-1]/1000
                allCsoils.loc[mod,site]['Csoildiff_steady']=dailydata[mod+site+'SUELE'][p].mean()/1000-dailydata[mod+site+'SUAMB'][p].mean()/1000
                if sitenum==0:
                    l[0].set_label(mod)
        ax.set(title=pool_longnames.get(p,p),xlabel='Transient change\n[kg C m$^{-2}$]',ylabel='Steady state change\n[kg C m$^{-2}$]')
ax.legend()
ax.axline((0,0),slope=1.0,ls=':',c='k',lw=0.5)

import statsmodels.formula.api as smf
# fit=smf.ols('Csoildiff_steady ~ 0 + Csoildiff_trans*C(Model,Treatment)',data=allCsoils.reset_index()).fit()
for modnum,mod in enumerate(mods):
    if mod in allCsoils and allCsoils.loc[mod].any().all():
        fit=smf.ols('Csoildiff_steady ~ Csoildiff_trans',data=allCsoils.loc[mod]).fit()
        if fit.pvalues['Csoildiff_trans']>=0.05:
            ls=':'
        else:
            ls='-'
        ax.axline((0,fit.params['Intercept']),slope=fit.params['Csoildiff_trans'],c='C%d'%modnum,ls=ls)

import FACE_measurements
# ORNL also available for 90 cm but using 15 to be consistent with Duke
obs_protfrac={
    'ORNL':FACE_measurements.soilC_ORNL_prot_15cm/FACE_measurements.soilC_ORNL_15cm,
    'DUKE':FACE_measurements.soilC_Duke_prot_15cm/(FACE_measurements.soilC_Duke_unprot_15cm+FACE_measurements.soilC_Duke_prot_15cm),
    'RHIN':FACE_measurements.RHIN_Hofmockel_2011['MAOM_amb'][0]/(FACE_measurements.RHIN_Hofmockel_2011['MAOM_amb'][0]+
                                                                 FACE_measurements.RHIN_Hofmockel_2011['cPOM_amb'][0]+
                                                                 FACE_measurements.RHIN_Hofmockel_2011['fPOM_amb'][0]),
    'KSCO':FACE_measurements.KSCO_heavyfrac/(FACE_measurements.KSCO_heavyfrac+FACE_measurements.KSCO_lightfrac)
}


f,a=plt.subplots(ncols=4,clear=True,num='Protected fraction by site')
sites_prot=list(obs_protfrac.keys())
for num,site in enumerate(sites_prot):
    a[num].bar(0,obs_protfrac[site],color='k')

    a[num].bar(1,(annualdata['CABL'+site+'AMB']['CPSOM']).mean()/(annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']+annualdata['CABL'+site+'AMB']['CFSOM']).mean(),color=mod_colors[mods.index('CABL')],edgecolor='k')
    a[num].bar(1,(annualdata['CABL'+site+'AMB']['CSSOM']).mean()/(annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']+annualdata['CABL'+site+'AMB']['CFSOM']).mean(),
               bottom=(annualdata['CABL'+site+'AMB']['CPSOM']).mean()/(annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']+annualdata['CABL'+site+'AMB']['CFSOM']).mean(),
               color=mod_colors[mods.index('CABL')],hatch='//')
    a[num].bar(2,(annualdata['CLM4'+site+'AMB']['SOIL4C']).mean()/(annualdata['CLM4'+site+'AMB']['SOIL3C']+annualdata['CLM4'+site+'AMB']['SOIL4C']+annualdata['CLM4'+site+'AMB']['SOIL2C']+annualdata['CLM4'+site+'AMB']['SOIL1C']).mean(),color=mod_colors[mods.index('CLM4')],edgecolor='k')
    a[num].bar(2,(annualdata['CLM4'+site+'AMB']['SOIL3C']).mean()/(annualdata['CLM4'+site+'AMB']['SOIL3C']+annualdata['CLM4'+site+'AMB']['SOIL4C']+annualdata['CLM4'+site+'AMB']['SOIL2C']+annualdata['CLM4'+site+'AMB']['SOIL1C']).mean(),
               bottom=(annualdata['CLM4'+site+'AMB']['SOIL4C']).mean()/(annualdata['CLM4'+site+'AMB']['SOIL3C']+annualdata['CLM4'+site+'AMB']['SOIL4C']+annualdata['CLM4'+site+'AMB']['SOIL2C']+annualdata['CLM4'+site+'AMB']['SOIL1C']).mean(),
               color=mod_colors[mods.index('CLM4')],hatch='//')
    if 'CLM5'+site+'AMB' in annualdata:
        a[num].bar(3,(annualdata['CLM5'+site+'AMB']['SOIL3C']).mean()/(annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']+annualdata['CLM5'+site+'AMB']['SOIL1C']).mean(),color=mod_colors[mods.index('CLM5')],edgecolor='k')
        a[num].bar(3,(annualdata['CLM5'+site+'AMB']['SOIL2C']).mean()/(annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']+annualdata['CLM5'+site+'AMB']['SOIL1C']).mean(),
                   bottom=(annualdata['CLM5'+site+'AMB']['SOIL3C']).mean()/(annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']+annualdata['CLM5'+site+'AMB']['SOIL1C']).mean(),
                   color=mod_colors[mods.index('CLM5')],hatch='//')
    a[num].bar(4,(annualdata['DAYC'+site+'AMB']['CPSOM']).mean()/(annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']+annualdata['DAYC'+site+'AMB']['CFSOM']).mean(),color=mod_colors[mods.index('DAYC')],edgecolor='k')
    a[num].bar(4,(annualdata['DAYC'+site+'AMB']['CSSOM']).mean()/(annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']+annualdata['DAYC'+site+'AMB']['CFSOM']).mean(),
               bottom=(annualdata['DAYC'+site+'AMB']['CPSOM']).mean()/(annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']+annualdata['DAYC'+site+'AMB']['CFSOM']).mean(),
               color=mod_colors[mods.index('DAYC')],hatch='//')
    a[num].bar(5,(annualdata['GDAY'+site+'AMB']['CPASSIVE']).mean()/(annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']+annualdata['GDAY'+site+'AMB']['CACTIVE']).mean(),color=mod_colors[mods.index('GDAY')],edgecolor='k')
    a[num].bar(5,(annualdata['GDAY'+site+'AMB']['CSLOW']).mean()/(annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']+annualdata['GDAY'+site+'AMB']['CACTIVE']).mean(),
               bottom=(annualdata['GDAY'+site+'AMB']['CPASSIVE']).mean()/(annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']+annualdata['GDAY'+site+'AMB']['CACTIVE']).mean(),
               color=mod_colors[mods.index('GDAY')],hatch='//')
    a[num].bar(6,(dailydata['ORCH'+site+'SUAMB']['CPSOM']).mean()/(dailydata['ORCH'+site+'SUAMB']['CPSOM']+dailydata['ORCH'+site+'SUAMB']['CSSOM']+dailydata['ORCH'+site+'SUAMB']['CFSOM']).mean(),color=mod_colors[mods.index('ORCH')],edgecolor='k')
    a[num].bar(6,(dailydata['ORCH'+site+'SUAMB']['CSSOM']).mean()/(dailydata['ORCH'+site+'SUAMB']['CPSOM']+dailydata['ORCH'+site+'SUAMB']['CSSOM']+dailydata['ORCH'+site+'SUAMB']['CFSOM']).mean(),
               bottom=(dailydata['ORCH'+site+'SUAMB']['CPSOM']).mean()/(dailydata['ORCH'+site+'SUAMB']['CPSOM']+dailydata['ORCH'+site+'SUAMB']['CSSOM']+dailydata['ORCH'+site+'SUAMB']['CFSOM']).mean(),
               color=mod_colors[mods.index('ORCH')],hatch='//')
    a[num].bar(7,(annualdata['SDVM'+site+'AMB']['c08']).mean()/(annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']+annualdata['SDVM'+site+'AMB']['c01']+annualdata['SDVM'+site+'AMB']['c02']+annualdata['SDVM'+site+'AMB']['c03']+annualdata['SDVM'+site+'AMB']['c04']+annualdata['SDVM'+site+'AMB']['c05']+annualdata['SDVM'+site+'AMB']['c06']).mean(),color=mod_colors[mods.index('SDVM')],edgecolor='k')
    a[num].bar(7,(annualdata['SDVM'+site+'AMB']['c07']).mean()/(annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']+annualdata['SDVM'+site+'AMB']['c01']+annualdata['SDVM'+site+'AMB']['c02']+annualdata['SDVM'+site+'AMB']['c03']+annualdata['SDVM'+site+'AMB']['c04']+annualdata['SDVM'+site+'AMB']['c05']+annualdata['SDVM'+site+'AMB']['c06']).mean(),
               bottom=(annualdata['SDVM'+site+'AMB']['c08']).mean()/(annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']+annualdata['SDVM'+site+'AMB']['c01']+annualdata['SDVM'+site+'AMB']['c02']+annualdata['SDVM'+site+'AMB']['c03']+annualdata['SDVM'+site+'AMB']['c04']+annualdata['SDVM'+site+'AMB']['c05']+annualdata['SDVM'+site+'AMB']['c06']).mean(),
               color=mod_colors[mods.index('SDVM')],hatch='//')

    a[num].set_xticks(numpy.arange(8))
    a[num].set_xticklabels(['Obs','CABL','CLM4','CLM4.5','DAYCENT','GDAY','ORCHIDEE','SDVM'],rotation=90)
    a[num].set_ylim(0,1)
    a[num].set_title(site)
    a[num].set_ylabel('Slow/protected fraction')

mods_prot=list(turnovers.reset_index()['Model'].unique())
mods_prot.remove('OCNX')
# f,a=plt.subplots(num='Fraction by turnover time',clear=True,nrows=len(mods_prot)+1)
f,a=plt.subplot_mosaic(
[[0,1,'.'],
[2,3,'x'],
[4,5,'.'],
],num='Fraction by turnover time',clear=True,width_ratios=[1,1,0.5])
site_markers=['o','+','^','x','D','s']
for num,site in enumerate(sites):
    for modnum,mod in enumerate(mods_prot):
        a[modnum].set_xscale('log')
        if mod=='ORCH':
            a[modnum].plot(turnovers['Residence time'].loc[mod,model_soilpools[mod],site],(dailydata[mod+site+'SUAMB'][model_soilpools[mod]]).mean()/dailydata[mod+site+'SUAMB'][model_soilpools[mod]].mean().sum(),
                        marker=site_markers[sites.index(site)],linestyle='None',color=mod_colors[mods.index(mod)],label=site,ms=5.0)
        else:
            if site in turnovers.loc[mod].reset_index()['Site'].tolist():
                a[modnum].plot(turnovers['Residence time'].loc[mod,model_soilpools[mod],site],(annualdata[mod+site+'AMB'][model_soilpools[mod]]).mean()/annualdata[mod+site+'AMB'][model_soilpools[mod]].mean().sum(),
                        marker=site_markers[sites.index(site)],linestyle='None',color=mod_colors[mods.index(mod)],label=site,ms=5.0)
        # for pool in turnovers.loc[mod,:,site].index:
        #     if mod=='ORCH':
        #         a[modnum].plot(turnovers['Residence time'].loc[mod,pool,site],(dailydata[mod+site+'SUAMB'][pool]).mean()/dailydata[mod+site+'SUAMB'][model_soilpools[mod]].mean().sum(),
        #                    marker=site_markers[sites.index(site)],color=mod_colors[mods.index(mod)])
        #     else:
        #         a[modnum].plot(turnovers['Residence time'].loc[mod,pool,site],(annualdata[mod+site+'AMB'][pool]).mean()/annualdata[mod+site+'AMB'][model_soilpools[mod]].mean().sum(),
        #                    marker=site_markers[sites.index(site)],color=mod_colors[mods.index(mod)])
                
        a[modnum].set(ylim=(0,1),xlim=(1e-1,1e4),xlabel='Turnover time (years)',ylabel='Fraction of SOC',title=modelnames[mod])
        a[modnum].grid(True)
        a[modnum].set_title(f"({'abcdef'[modnum]})",loc='left')
a[0].legend(loc='upper left')
for num,site in enumerate(sites_prot):
    a['x'].bar(num,obs_protfrac[site],color='k')
    a['x'].plot(num,obs_protfrac[site]-0.1,marker=site_markers[num],c='0.5',ms=10.0)
a['x'].set_xticks(numpy.arange(len(sites_prot)),['ORNL','Duke','Rhinelander','Kennedy'])
a['x'].set(ylim=(0,1),title='(g) Meas. MAOM fraction',ylabel='Fraction of SOC')
# a['x'].set_title('(g)',loc='left')

# Do this comparing ambient and elevated
f,a=plt.subplots(ncols=4,clear=True,num='Protected time series')
sites_prot=list(obs_protfrac.keys())
for num,site in enumerate(sites_prot):
    a[num].axhline(obs_protfrac[site],color='k',ls='--',label='Obs')

    a[num].plot((annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM'])/(annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']+annualdata['CABL'+site+'AMB']['CFSOM']),color=mod_colors[mods.index('CABL')],label='CABLE')
    a[num].plot((annualdata['CLM4'+site+'AMB']['SOIL3C']+annualdata['CLM4'+site+'AMB']['SOIL4C'])/(annualdata['CLM4'+site+'AMB']['SOIL3C']+annualdata['CLM4'+site+'AMB']['SOIL4C']+annualdata['CLM4'+site+'AMB']['SOIL2C']+annualdata['CLM4'+site+'AMB']['SOIL1C']),color=mod_colors[mods.index('CLM4')],label='CLM4')
    if 'CLM5'+site+'AMB' in annualdata:
        a[num].plot((annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C'])/(annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']+annualdata['CLM5'+site+'AMB']['SOIL1C']),color=mod_colors[mods.index('CLM5')],label='CLM4.5')
    a[num].plot((annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM'])/(annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']+annualdata['DAYC'+site+'AMB']['CFSOM']),color=mod_colors[mods.index('DAYC')],label='DAYCENT')
    a[num].plot((annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW'])/(annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']+annualdata['GDAY'+site+'AMB']['CACTIVE']),color=mod_colors[mods.index('GDAY')],label='GDAY')
    a[num].plot(numpy.linspace(0,len(dailydata['ORCH'+site+'SUAMB']['YEAR'].unique()),len(dailydata['ORCH'+site+'SUAMB'])),(dailydata['ORCH'+site+'SUAMB']['CPSOM'])/(dailydata['ORCH'+site+'SUAMB']['CPSOM']+dailydata['ORCH'+site+'SUAMB']['CSSOM']+dailydata['ORCH'+site+'SUAMB']['CFSOM']),color=mod_colors[mods.index('ORCH')],label='ORCHIDEE')
    a[num].plot((annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07'])/(annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']+annualdata['SDVM'+site+'AMB']['c01']+annualdata['SDVM'+site+'AMB']['c02']+annualdata['SDVM'+site+'AMB']['c03']+annualdata['SDVM'+site+'AMB']['c04']+annualdata['SDVM'+site+'AMB']['c05']+annualdata['SDVM'+site+'AMB']['c06']),color=mod_colors[mods.index('SDVM')],label='SDGVM')

    a[num].set_ylim(0,1)
    a[num].set_title(site)
    a[num].set_ylabel('Slow/protected fraction')
    a[0].legend()

f,a=plt.subplots(ncols=7,clear=True,num='Protected fraction by model',figsize=(15,2.5))
sites_prot=list(obs_protfrac.keys())
mods_prot=['CABL','CLM4','CLM4.5','DAYCENT','GDAY','ORCHIDEE','SDVM']
for num,site in enumerate(sites_prot):
    # a[num].bar(0,obs_protfrac[site],color='k')

    a[0].plot(obs_protfrac[site],(annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']).mean()/(annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']+annualdata['CABL'+site+'AMB']['CFSOM']).mean(),'o',color=mod_colors[mods.index('CABL')])
    a[1].plot(obs_protfrac[site],(annualdata['CLM4'+site+'AMB']['SOIL4C']).mean()/(annualdata['CLM4'+site+'AMB']['SOIL3C']+annualdata['CLM4'+site+'AMB']['SOIL4C']+annualdata['CLM4'+site+'AMB']['SOIL2C']+annualdata['CLM4'+site+'AMB']['SOIL1C']).mean(),'o',color=mod_colors[mods.index('CLM4')])
    if 'CLM5'+site+'AMB' in annualdata:
        a[2].plot(obs_protfrac[site],(annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']).mean()/(annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']+annualdata['CLM5'+site+'AMB']['SOIL1C']).mean(),'o',color=mod_colors[mods.index('CLM5')])
    a[3].plot(obs_protfrac[site],(annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']).mean()/(annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']+annualdata['DAYC'+site+'AMB']['CFSOM']).mean(),'o',color=mod_colors[mods.index('DAYC')])
    a[4].plot(obs_protfrac[site],(annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']).mean()/(annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']+annualdata['GDAY'+site+'AMB']['CACTIVE']).mean(),'o',color=mod_colors[mods.index('GDAY')])
    a[5].plot(obs_protfrac[site],(dailydata['ORCH'+site+'SUAMB']['CPSOM']).mean()/(dailydata['ORCH'+site+'SUAMB']['CPSOM']+dailydata['ORCH'+site+'SUAMB']['CSSOM']+dailydata['ORCH'+site+'SUAMB']['CFSOM']).mean(),'o',color=mod_colors[mods.index('ORCH')])
    a[6].plot(obs_protfrac[site],(annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']).mean()/(annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']+annualdata['SDVM'+site+'AMB']['c01']+annualdata['SDVM'+site+'AMB']['c02']+annualdata['SDVM'+site+'AMB']['c03']+annualdata['SDVM'+site+'AMB']['c04']+annualdata['SDVM'+site+'AMB']['c05']+annualdata['SDVM'+site+'AMB']['c06']).mean(),'o',color=mod_colors[mods.index('SDVM')])

for num,ax in enumerate(a):
    ax.set(ylim=(0,1),xlim=(0,1),xlabel='Obs protected SOC frac',ylabel='Model protected SOC frac',title=mods_prot[num])
a[0].legend(labels=sites_prot)

f,axs=plt.subplots(nrows=2,num='Protfrac vs change',clear=True,figsize=(14,5))
for site in sites_prot:

    if mod+site+'AMB' in annualdata:
        amb=annualdata[mod+site+'AMB']
    else:
        print(f"{mod+site+'AMB'} not found in dataset")
        continue
    if mod+site+'ELE' in annualdata:
        ele=annualdata[mod+site+'ELE']
    else:
        print(f"{mod+site+'ELE'} not found in dataset")
        continue
    
    a=axs[0]
    a.plot((annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']).mean()/(annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']+annualdata['CABL'+site+'AMB']['CFSOM']).mean(),(annualdata['CABL'+site+'ELE']['CSOIL']/annualdata['CABL'+site+'AMB']['CSOIL']).iloc[-1],'o',color='C0')
    a.plot((annualdata['CLM4'+site+'AMB']['SOIL4C']).mean()/(annualdata['CLM4'+site+'AMB']['SOIL3C']+annualdata['CLM4'+site+'AMB']['SOIL4C']+annualdata['CLM4'+site+'AMB']['SOIL2C']+annualdata['CLM4'+site+'AMB']['SOIL1C']).mean(),(annualdata['CLM4'+site+'ELE']['CSOIL']/annualdata['CLM4'+site+'AMB']['CSOIL']).iloc[-1],'o',color='C1')
    if 'CLM5'+site+'AMB' in annualdata:
        a.plot((annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']).mean()/(annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']+annualdata['CLM5'+site+'AMB']['SOIL1C']).mean(),(annualdata['CLM5'+site+'ELE']['CSOIL']/annualdata['CLM5'+site+'AMB']['CSOIL']).iloc[-1],'o',color='C2')
    a.plot((annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']).mean()/(annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']+annualdata['DAYC'+site+'AMB']['CFSOM']).mean(),(annualdata['DAYC'+site+'ELE']['CSOIL']/annualdata['DAYC'+site+'AMB']['CSOIL']).iloc[-1],'o',color='C3')
    a.plot((annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']).mean()/(annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']+annualdata['GDAY'+site+'AMB']['CACTIVE']).mean(),(annualdata['GDAY'+site+'ELE']['CSOIL']/annualdata['GDAY'+site+'AMB']['CSOIL']).iloc[-1],'o',color='C4')
    a.plot((dailydata['ORCH'+site+'SUAMB']['CPSOM']).mean()/(dailydata['ORCH'+site+'SUAMB']['CPSOM']+dailydata['ORCH'+site+'SUAMB']['CSSOM']+dailydata['ORCH'+site+'SUAMB']['CFSOM']).mean(),(annualdata['ORCH'+site+'ELE']['CSOIL']/annualdata['ORCH'+site+'AMB']['CSOIL']).iloc[-1],'o',color='C5')
    a.plot((annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']).mean()/(annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']+annualdata['SDVM'+site+'AMB']['c01']+annualdata['SDVM'+site+'AMB']['c02']+annualdata['SDVM'+site+'AMB']['c03']+annualdata['SDVM'+site+'AMB']['c04']+annualdata['SDVM'+site+'AMB']['c05']+annualdata['SDVM'+site+'AMB']['c06']).mean(),(annualdata['SDVM'+site+'ELE']['CSOIL']/annualdata['SDVM'+site+'AMB']['CSOIL']).iloc[-1],'o',color='C6')

    a=axs[1]
    a.plot((annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']).mean()/(annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']+annualdata['CABL'+site+'AMB']['CFSOM']).mean(),(annualdata['CABL'+site+'ELE']['CSOIL']/annualdata['CABL'+site+'AMB']['CSOIL']).iloc[-1]/(annualdata['CABL'+site+'ELE']['NPP']/annualdata['CABL'+site+'AMB']['NPP']).mean(),'o',color='C0')
    a.plot((annualdata['CLM4'+site+'AMB']['SOIL4C']).mean()/(annualdata['CLM4'+site+'AMB']['SOIL3C']+annualdata['CLM4'+site+'AMB']['SOIL4C']+annualdata['CLM4'+site+'AMB']['SOIL2C']+annualdata['CLM4'+site+'AMB']['SOIL1C']).mean(),(annualdata['CLM4'+site+'ELE']['CSOIL']/annualdata['CLM4'+site+'AMB']['CSOIL']).iloc[-1]/(annualdata['CLM4'+site+'ELE']['NPP']/annualdata['CLM4'+site+'AMB']['NPP']).mean(),'o',color='C1')
    if 'CLM5'+site+'AMB' in annualdata:
        a.plot((annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']).mean()/(annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']+annualdata['CLM5'+site+'AMB']['SOIL1C']).mean(),(annualdata['CLM5'+site+'ELE']['CSOIL']/annualdata['CLM5'+site+'AMB']['CSOIL']).iloc[-1]/(annualdata['CLM5'+site+'ELE']['NPP']/annualdata['CLM5'+site+'AMB']['NPP']).mean(),'o',color='C2')
    a.plot((annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']).mean()/(annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']+annualdata['DAYC'+site+'AMB']['CFSOM']).mean(),(annualdata['DAYC'+site+'ELE']['CSOIL']/annualdata['DAYC'+site+'AMB']['CSOIL']).iloc[-1]/(annualdata['DAYC'+site+'ELE']['NPP']/annualdata['DAYC'+site+'AMB']['NPP']).mean(),'o',color='C3')
    a.plot((annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']).mean()/(annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']+annualdata['GDAY'+site+'AMB']['CACTIVE']).mean(),(annualdata['GDAY'+site+'ELE']['CSOIL']/annualdata['GDAY'+site+'AMB']['CSOIL']).iloc[-1]/(annualdata['GDAY'+site+'ELE']['NPP']/annualdata['GDAY'+site+'AMB']['NPP']).mean(),'o',color='C4')
    a.plot((dailydata['ORCH'+site+'SUAMB']['CPSOM']).mean()/(dailydata['ORCH'+site+'SUAMB']['CPSOM']+dailydata['ORCH'+site+'SUAMB']['CSSOM']+dailydata['ORCH'+site+'SUAMB']['CFSOM']).mean(),(annualdata['ORCH'+site+'ELE']['CSOIL']/annualdata['ORCH'+site+'AMB']['CSOIL']).iloc[-1]/(annualdata['ORCH'+site+'ELE']['NPP']/annualdata['ORCH'+site+'AMB']['NPP']).mean(),'o',color='C5')
    a.plot((annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']).mean()/(annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']+annualdata['SDVM'+site+'AMB']['c01']+annualdata['SDVM'+site+'AMB']['c02']+annualdata['SDVM'+site+'AMB']['c03']+annualdata['SDVM'+site+'AMB']['c04']+annualdata['SDVM'+site+'AMB']['c05']+annualdata['SDVM'+site+'AMB']['c06']).mean(),(annualdata['SDVM'+site+'ELE']['CSOIL']/annualdata['SDVM'+site+'AMB']['CSOIL']).iloc[-1]/(annualdata['SDVM'+site+'ELE']['NPP']/annualdata['SDVM'+site+'AMB']['NPP']).mean(),'o',color='C6')


axs[0].legend(labels=mods_prot)
axs[0].set(xlabel='Model protected fraction of SOC',ylabel='Model SOC change over transient')
axs[1].set(xlabel='Model protected fraction of SOC',ylabel='Model SOC change normalized by NPP change')

# Try plotting long-term SOC change vs short-term NPP change?
# Maybe use litter deposition instead of NPP?
f,a=plt.subplots(nrows=1,num='SOC vs NPP',clear=True,figsize=(14,5))
cmap=plt.get_cmap('Reds')
nppdiff=[]
socdiff=[]
protfrac=[]
nppdiff_su=[]
socdiff_su=[]
protfrac_su=[]
for site in sites_prot:

    if mod+site+'AMB' in annualdata:
        amb=annualdata[mod+site+'AMB']
    else:
        print(f"{mod+site+'AMB'} not found in dataset")
        continue
    if mod+site+'ELE' in annualdata:
        ele=annualdata[mod+site+'ELE']
    else:
        print(f"{mod+site+'ELE'} not found in dataset")
        continue
    
    nppdiff.append((annualdata['CABL'+site+'ELE']['NPP']/annualdata['CABL'+site+'AMB']['NPP']).mean()-1)
    socdiff.append((annualdata['CABL'+site+'ELE']['CSOIL']/annualdata['CABL'+site+'AMB']['CSOIL']).iloc[-1]-1)
    protfrac.append((annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']).mean()/(annualdata['CABL'+site+'AMB']['CPSOM']+annualdata['CABL'+site+'AMB']['CSSOM']+annualdata['CABL'+site+'AMB']['CFSOM']).mean())
    nppdiff.append((annualdata['CLM4'+site+'ELE']['NPP']/annualdata['CLM4'+site+'AMB']['NPP']).mean()-1)
    socdiff.append((annualdata['CLM4'+site+'ELE']['CSOIL']/annualdata['CLM4'+site+'AMB']['CSOIL']).iloc[-1]-1)
    protfrac.append((annualdata['CLM4'+site+'AMB']['SOIL4C']).mean()/(annualdata['CLM4'+site+'AMB']['SOIL3C']+annualdata['CLM4'+site+'AMB']['SOIL4C']+annualdata['CLM4'+site+'AMB']['SOIL2C']+annualdata['CLM4'+site+'AMB']['SOIL1C']).mean())
    if 'CLM5'+site+'AMB' in annualdata:
        nppdiff.append((annualdata['CLM5'+site+'ELE']['NPP']/annualdata['CLM5'+site+'AMB']['NPP']).mean()-1)
        socdiff.append((annualdata['CLM5'+site+'ELE']['CSOIL']/annualdata['CLM5'+site+'AMB']['CSOIL']).iloc[-1]-1)
        protfrac.append((annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']).mean()/(annualdata['CLM5'+site+'AMB']['SOIL3C']+annualdata['CLM5'+site+'AMB']['SOIL2C']+annualdata['CLM5'+site+'AMB']['SOIL1C']).mean())
    nppdiff.append((annualdata['DAYC'+site+'ELE']['NPP']/annualdata['DAYC'+site+'AMB']['NPP']).mean()-1)
    socdiff.append((annualdata['DAYC'+site+'ELE']['CSOIL']/annualdata['DAYC'+site+'AMB']['CSOIL']).iloc[-1]-1)
    protfrac.append((annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']).mean()/(annualdata['DAYC'+site+'AMB']['CPSOM']+annualdata['DAYC'+site+'AMB']['CSSOM']+annualdata['DAYC'+site+'AMB']['CFSOM']).mean())
    nppdiff.append((annualdata['GDAY'+site+'ELE']['NPP']/annualdata['GDAY'+site+'AMB']['NPP']).mean()-1)
    socdiff.append((annualdata['GDAY'+site+'ELE']['CSOIL']/annualdata['GDAY'+site+'AMB']['CSOIL']).iloc[-1]-1)
    protfrac.append((annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']).mean()/(annualdata['GDAY'+site+'AMB']['CPASSIVE']+annualdata['GDAY'+site+'AMB']['CSLOW']+annualdata['GDAY'+site+'AMB']['CACTIVE']).mean())
    nppdiff.append((annualdata['ORCH'+site+'ELE']['NPP']/annualdata['ORCH'+site+'AMB']['NPP']).mean()-1)
    socdiff.append((annualdata['ORCH'+site+'ELE']['CSOIL']/annualdata['ORCH'+site+'AMB']['CSOIL']).iloc[-1]-1)
    protfrac.append((dailydata['ORCH'+site+'SUAMB']['CPSOM']).mean()/(dailydata['ORCH'+site+'SUAMB']['CPSOM']+dailydata['ORCH'+site+'SUAMB']['CSSOM']+dailydata['ORCH'+site+'SUAMB']['CFSOM']).mean())
    nppdiff.append((annualdata['SDVM'+site+'ELE']['NPP']/annualdata['SDVM'+site+'AMB']['NPP']).mean()-1)
    socdiff.append((annualdata['SDVM'+site+'ELE']['CSOIL']/annualdata['SDVM'+site+'AMB']['CSOIL']).iloc[-1]-1)
    protfrac.append((annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']).mean()/(annualdata['SDVM'+site+'AMB']['c08']+annualdata['SDVM'+site+'AMB']['c07']+annualdata['SDVM'+site+'AMB']['c01']+annualdata['SDVM'+site+'AMB']['c02']+annualdata['SDVM'+site+'AMB']['c03']+annualdata['SDVM'+site+'AMB']['c04']+annualdata['SDVM'+site+'AMB']['c05']+annualdata['SDVM'+site+'AMB']['c06']).mean())


    nppdiff_su.append((dailydata['CABL'+site+'SUELE']['NPP']/dailydata['CABL'+site+'SUAMB']['NPP']).mean()-1)
    socdiff_su.append((dailydata['CABL'+site+'SUELE']['CSOIL']/dailydata['CABL'+site+'SUAMB']['CSOIL']).iloc[-1]-1)
    protfrac_su.append((dailydata['CABL'+site+'SUAMB']['CPSOM']+dailydata['CABL'+site+'SUAMB']['CSSOM']).mean()/(dailydata['CABL'+site+'SUAMB']['CPSOM']+dailydata['CABL'+site+'SUAMB']['CSSOM']+dailydata['CABL'+site+'SUAMB']['CFSOM']).mean())
    nppdiff_su.append((dailydata['CLM4'+site+'SUELE']['NPP']/dailydata['CLM4'+site+'SUAMB']['NPP']).mean()-1)
    socdiff_su.append((dailydata['CLM4'+site+'SUELE']['CSOIL']/dailydata['CLM4'+site+'SUAMB']['CSOIL']).iloc[-1]-1)
    protfrac_su.append((dailydata['CLM4'+site+'SUAMB']['SOIL4C']).mean()/(dailydata['CLM4'+site+'SUAMB']['SOIL3C']+dailydata['CLM4'+site+'SUAMB']['SOIL4C']+dailydata['CLM4'+site+'SUAMB']['SOIL2C']+dailydata['CLM4'+site+'SUAMB']['SOIL1C']).mean())
    if 'CLM5'+site+'SUAMB' in dailydata:
        nppdiff_su.append((dailydata['CLM5'+site+'SUELE']['NPP']/dailydata['CLM5'+site+'SUAMB']['NPP']).mean()-1)
        socdiff_su.append((dailydata['CLM5'+site+'SUELE']['CSOIL']/dailydata['CLM5'+site+'SUAMB']['CSOIL']).iloc[-1]-1)
        protfrac_su.append((dailydata['CLM5'+site+'SUAMB']['SOIL3C']+dailydata['CLM5'+site+'SUAMB']['SOIL2C']).mean()/(dailydata['CLM5'+site+'SUAMB']['SOIL3C']+dailydata['CLM5'+site+'SUAMB']['SOIL2C']+dailydata['CLM5'+site+'SUAMB']['SOIL1C']).mean())
    nppdiff_su.append((dailydata['GDAY'+site+'SUELE']['NPP']/dailydata['GDAY'+site+'SUAMB']['NPP']).mean()-1)
    socdiff_su.append((dailydata['GDAY'+site+'SUELE']['CSOIL']/dailydata['GDAY'+site+'SUAMB']['CSOIL']).iloc[-1]-1)
    protfrac_su.append((dailydata['GDAY'+site+'SUAMB']['CPASSIVE']+dailydata['GDAY'+site+'SUAMB']['CSLOW']).mean()/(dailydata['GDAY'+site+'SUAMB']['CPASSIVE']+dailydata['GDAY'+site+'SUAMB']['CSLOW']+dailydata['GDAY'+site+'SUAMB']['CACTIVE']).mean())
    nppdiff_su.append((dailydata['ORCH'+site+'SUELE']['NPP']/dailydata['ORCH'+site+'SUAMB']['NPP']).mean()-1)
    socdiff_su.append((dailydata['ORCH'+site+'SUELE']['CSOIL']/dailydata['ORCH'+site+'SUAMB']['CSOIL']).iloc[-1]-1)
    protfrac_su.append((dailydata['ORCH'+site+'SUAMB']['CPSOM']).mean()/(dailydata['ORCH'+site+'SUAMB']['CPSOM']+dailydata['ORCH'+site+'SUAMB']['CSSOM']+dailydata['ORCH'+site+'SUAMB']['CFSOM']).mean())
    nppdiff_su.append((dailydata['SDVM'+site+'SUELE']['NPP']/dailydata['SDVM'+site+'SUAMB']['NPP']).mean()-1)
    socdiff_su.append((dailydata['SDVM'+site+'SUELE']['CSOIL']/dailydata['SDVM'+site+'SUAMB']['CSOIL']).iloc[-1]-1)
    protfrac_su.append((dailydata['SDVM'+site+'SUAMB']['c08']+dailydata['SDVM'+site+'SUAMB']['c07']).mean()/(dailydata['SDVM'+site+'SUAMB']['c08']+dailydata['SDVM'+site+'SUAMB']['c07']+dailydata['SDVM'+site+'SUAMB']['c01']+dailydata['SDVM'+site+'SUAMB']['c02']+dailydata['SDVM'+site+'SUAMB']['c03']+dailydata['SDVM'+site+'SUAMB']['c04']+dailydata['SDVM'+site+'SUAMB']['c05']+dailydata['SDVM'+site+'SUAMB']['c06']).mean())


a.scatter(nppdiff,socdiff,c=protfrac,cmap=cmap)
a.scatter(nppdiff_su,socdiff_su,c=protfrac_su,cmap=cmap,marker='^')
a.set(xlabel='Mean relative change in NPP',ylabel='Mean relative change in SOC')
cb=f.colorbar(plt.cm.ScalarMappable(cmap=cmap),ax=a)
cb.set_label('Protected C fraction')
a.axline((1.0,1.0),slope=1.0,ls=':',lw=0.5,c='k')

# import statsmodels.formula.api as smf
# fit=smf.ols('socdiff ~ nppdiff*protfrac',data=pandas.DataFrame({'nppdiff':nppdiff,'socdiff':socdiff,'protfrac':protfrac})).fit()

# Look at change in protected/slow pools over time vs total C pools over time?
# Look at long-term change in NPP vs total SOC change
# Add observation comparison of total SOC for each site, similar to procted fraction by site var plot
# End of steady state numbers will need to bring in NPP and litterfall aspects. Some of this was covered already in Anthony's GBC paper about long-term responses
# Think about throwing desert site out of the analysis

plt.show()

# for mod in model_soilpools.keys():
#     plot_mod(mod)
