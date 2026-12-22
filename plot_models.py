import pandas
import numpy as np
import matplotlib.pyplot as plt


sitenames={'KSCO':'Kennedy','NDFF':'Nevada','ORNL':'ORNL','DUKE':'Duke',
            'RHIN':'Rhinelander','PHAC':'PHACE'}

modelnames={'CLM4':'CLM4.0','CLM5':'CLM4.5','DAYC':'DAYCENT','CABL':'CABLE','JULE':'JULES',
            'LPJG':'LPJ-GUESS','OCNX':'OCN','TECO':'TECO','ORCH':'ORCHIDEE','GDAY':'GDAY',
            'ISAM':'ISAM','SDVM':'SDGVM'}

sites=['ORNL','DUKE','RHIN','KSCO','PHAC','NDFF']
models=list(modelnames.keys())

mod_colors=['C%d'%n for n in range(10)]+['m',"#E4AD14"]
site_markers=['o','+','^','x','D','s']

# Site data
# Duke
# Drake et al 2011, Ecol Letters
# Data reflect 2003-2007
Duke_Drake_2011=dict(
litterfall_ambient = 370, #g C/m2/year
litterfall_elevated = 447, #g C/m2/year
O_horizon_C_ambient = 1081, # g C/m2
O_horizon_C_elevated = 1246, # g C/m2
mineralsoil_C_ambient=2988,
mineralsoil_C_elev=3004,
collected_date=2005 # Averaged, might want to include range instead
)
# Table 2 in Lichter et al 2005 (C 15-30 cm rows are swapped around)
Duke_Lichter_2005=dict(
soilC_30cm_ambient=np.array([1977+854,1901+640,2407+980]),soilC_30cm_ambient_err=np.array([(18**2+28**2)**0.5,(52**2+52**2)**0.5,(141**2+61**2)**0.5]),
soilC_30cm_elev=np.array([2142+887,2208+747,2734+1091]),soilC_30cm_elev_err=np.array([(94**2+49**2)**0.5,(136**2+46**2)**0.5,(96**2+47**2)**0.5]),
years=[1996,1999,2002]
)
Duke_Lichter_2008=dict(
soilC_25cm_ambient=3917,soilC_25cm_err_amb=258, # Table 4
soilC_25cm_elev=4323,soilC_25cm_err_elev=719,
soilC_year=2005,
forestfloorC_ambient=[488, 700,1003,785],# Err about 100
forestfloorC_elev=[530,880,1270,1050],
forestfloor_years=[1996,1999,2002,2005]
)
# Schlesinger and Lichter 2001 has soil data but it's the same time points as Lichter 2005

# Finzi et al 2006, Ecology
Duke_Finzi_2006=dict(
biomass_turnover_ambient=np.array([412,527,609,683,701,642,659])*0.45, # Combined litterfall+fine root turnover. g dry mass/m2/year
biomass_turnover_elev=np.array([428,565,716,829,838,761,823])*0.45,
years=[1996,1997,1998,1999,2000,2001,2002]
)

# ORNL: Iversen et al., 2012, GCB. Collected June 2009.
ORNL_Iversen_2012=dict(
top=np.array([0,5,15,30,45,60]),   # cm layer depth
bot=np.array([5,15,30,45,60,90]),   # cm layer depth
totalC_Iversen_ambient=np.array([30.8,18.3,11.3,5.7,3.4,2.8]),  # kg C/m3
totalC_Iversen_ambient_error=np.array([1.0,0.5,0.4,0.7,0.5,0.4]),
totalC_Iversen_elev=np.array([36.8,20.1,14.4,7.0,4.2,3.2]),  # kg C/m3
totalC_Iversen_elev_error=np.array([3.7,0.3,0.3,2.5,1.9,0.8]), 
collected_date=2009
)
# Iversen et al 2008, New Phyt (root inputs)
# Root %C averaged 45%
ORNL_Iversen_2008=dict(
years=np.arange(1998,2007),
rootCinput_amb=(np.array([75,123,83,76,41,45,100,17,27])+np.array([25,66,34,82,66,43,36,30,10]))*0.45, # Biomass g/m2/year
rootCinput_elev=(np.array([37,111,92,97,110,77,100,82,53])+np.array([42,91,86,97,87,89,84,107,60]))*0.45
)

ORNL_Jastrow_2005=dict(
year=1998+np.array([0,3,5]),
soilC_15cm_amb=np.array([2673,2788,2731])*1e-3,
soilC_15cm_elev=np.array([2795,2869,2996])*1e-3,
soilC_15cm_amb_err=np.array([2673-2566,2971-2788,2731-2632])*1e-3,
soilC_15cm_elev_err=np.array([2869-2795,3164-2869,3192-2996])*1e-3
)

# Soil C to 30 cm gC/m2
ORNL_Jastrow_spreadsheet=dict(
    years=np.array([1997,2002]),
    soilC_30cm_elev=np.array([[4434,4355],[4709,5298]]).mean(axis=0),
    soilC_30cm_elev_err=np.array([[4434,4355],[4709,5298]]).std(axis=0)/np.sqrt(2),
    soilC_30cm_amb=np.array([[3750,3720],[4393,4474],[4005,4225]]).mean(axis=0),
    soilC_30cm_amb_err=np.array([[3750,3720],[4393,4474],[4005,4225]]).std(axis=0)/np.sqrt(3)
)

# ORNL root turnover from http://cdiac.ess-dive.lbl.gov/ftp/FACE/ornldata/fine_roots/root_annual_totals.dat
# Units are g/m2
ORNL_root_turnover_data=pandas.read_table('../Data/data plots/ORNL_root_annual_totals.dat.txt',skip_blank_lines=False,skiprows=[0,1,2,3,4,5,6,7,9,10],sep=r'\s+') 
# Need to keep track of which rings were ambient (1,2) and elevated (3,4,5)
rootmortality_integrated=ORNL_root_turnover_data.groupby(['Year','Ring'],as_index=False).sum().drop(columns='Depth')
rootmortality_integrated['Treatment']='A'
rootmortality_integrated['Treatment']=rootmortality_integrated['Treatment'].where(rootmortality_integrated['Ring']>=3,'E')

ORNL_rootdata=dict(
mortality_amb=rootmortality_integrated.groupby(['Year','Treatment']).mean()['Mortality'][:,'A']*0.45,
mortality_elev=rootmortality_integrated.groupby(['Year','Treatment']).mean()['Mortality'][:,'E']*0.45,
mortality_amb_err=rootmortality_integrated.groupby(['Year','Treatment']).std()['Mortality'][:,'A']*0.45,
mortality_elev_err=rootmortality_integrated.groupby(['Year','Treatment']).std()['Mortality'][:,'E']*0.45,
year=rootmortality_integrated['Year'].unique()
)

#NPP synthesis
ORNL_NPP_synth=pandas.read_excel('../Data/data plots/ORNL_NPP_synthesis.xlsx',header=1)
ORNL_NPP_data=dict(
leaflitter_amb=ORNL_NPP_synth.groupby(['Year','CO2']).mean()['Leaf'][:,'amb']*0.45,
leaflitter_amb_err=ORNL_NPP_synth.groupby(['Year','CO2']).std()['Leaf'][:,'amb']*0.45,
leaflitter_elev=ORNL_NPP_synth.groupby(['Year','CO2']).mean()['Leaf'][:,'elev']*0.45,
leaflitter_elev_err=ORNL_NPP_synth.groupby(['Year','CO2']).std()['Leaf'][:,'elev']*0.45,
year=ORNL_NPP_synth['Year'].unique()
)

# Koyama et al 2019, Geoderma

# Evans et al 2014 NCC. gC/m2 to 1 m
NDFF_Evans_2014=dict(
SOC_amb=800e-3,
SOC_elev=972e-3,
SOC_amb_err=100e-3,
SOC_elev_err=120e-3,
year=2007
)

# Hungate et al 2013 New Phyt. 11 years of eCO2.
KSCO_Hungate_2013=dict(
soilC_100cm_amb=5513.,
soilC_100cm_elev=5025.,
soilC_100cm_amb_err=411.,
soilC_100cm_elev_err=647.,
soilC_60_100_amb=1547.,
soilC_60_100_elev=1877.,
soilC_60_100_amb_err=129.,
soilC_60_100_elev_err=360.,
year=2007,
litterlayer_amb=332.,
litterlayer_elev=368.,
)

# Langley et al 2009
KSCO_Langley_2009=dict(
year=2002,
soilC_30cm_amb=(25.02*1e-3*0.8*10 + 4.787*1e-3*1.12*20)*100**2, # SOC in g/kg * BD in g/cm3 = gC/m2
soilC_30cm_elev=(19.78e-3*10*0.84 + 4.112e-3*20*1.19)*100**2,
soilC_30_60cm_amb=1625e-6*30*1.49,
soilC_30_60cm_elev=1857e-6*30*1.49,
)

# Hungate et al 2006 Ecology
# Check fine root biomass and turnover data -- fine root biomass was very high. Anthony says these are available. They have root production estimates
KSCO_Hungate_2006=dict(
year=np.arange(1997,2003),
litterfall_amb=np.array([85,219,150,157,228,224])*0.45, # Assuming 45% C. Couldn't find the actual number for this site in these papers
litterfall_elev=np.array([105,290,196,232,291,263])*0.45
)

# Hofmockel et al 2011 SBB. Depth is 20 cm
# Error bars on the order of 10% of MAOM or 20 g for POM, so around 300 g
RHIN_Hofmockel_2011=dict(
year=np.array([2003,2004,2007]),
cPOM_amb=np.array([458,446,501]),
cPOM_elev=np.array([437,457,584]),
fPOM_amb=np.array([527,470,509]),
fPOM_elev=np.array([546,503,568]),
MAOM_amb=np.array([2786,2758,2891]),
MAOM_elev=np.array([2989,2893,2842])
)

# Dickson et al 2000. Table A2 says soils were collected to 10 cm depth in 1997
RHIN_Dickson_2000=dict(year=1997,
                       SOC_amb=np.array([1.79*1.25,1.56*1.16,1.27*1.4]).mean()*0.2*1e3/100,# %C*BD[Mg/m3] -> kg/m2 (assuming 20 cm depth for comparison with Hofmockel even though core was top 10 cm)
                       SOC_elev=np.array([2.09*1.21,1.46*1.32,1.48*1.38]).mean()*0.2*1e3/100,
                       )
RHIN_Dickson_2000['SOC_amb_err']=np.array([1.79*1.25,1.56*1.16,1.27*1.4]).std()/3**0.5*0.2*1e3/100
RHIN_Dickson_2000['SOC_elev_err']=np.array([2.09*1.21,1.46*1.32,1.48*1.38]).std()/3**0.5*0.2*1e3/100

RHIN_Talhelm_2012=dict(
aspen_birch_litter_amb=np.array([222,191,200,179,220,215,240]),
aspen_birch_litter_elev=np.array([309,264,293,222,271,259,258]),
aspen_maple_litter_amb=np.array([90,240,119,151,118,132,142]),
aspen_maple_litter_elev=np.array([185,311,217,258,178,180,188]),
aspen_litter_amb=np.array([180,212,188,153,197,207,205]),
aspen_litter_elev=np.array([250,279,226,208,272,246,289]),
year=np.arange(2002,2009)
)

# Percent C to 15 cm from supplemental Figure S2. Error bars are around 0.1 %C
PHAC_Carrillo_2018=dict(
year=np.array([2005,2007,2008,2009,2010,2011,2012,2013]),
pctC_amb=np.array([1.44,1.87,1.66,1.71,1.70,1.74,1.75,1.35]),
pctC_elev=np.array([1.29,1.82,1.51,1.70,1.61,1.70,1.89,1.455])
)

PHAC_Mueller_2016=dict(
    year=np.arange(2007,2014),
    AGB_amb=pandas.read_csv('../Data/data plots/Mueller et al 2016 PHACE AG biomass ambient.csv')['Curve1'].to_numpy(),
    AGB_elev=pandas.read_csv('../Data/data plots/Mueller et al 2016 PHACE AG biomass elev.csv')['Curve1'].to_numpy(),
    rootbiomass_amb=pandas.read_csv('../Data/data plots/Mueller et al 2016 PHACE root biomass amb.csv')['Curve1'].to_numpy(),
    rootbiomass_elev=pandas.read_csv('../Data/data plots/Mueller et al 2016 PHACE root biomass elev.csv')['Curve1'].to_numpy()
)

# ORNL measured soil C to 30 cm
iversen_amb=(ORNL_Iversen_2012['totalC_Iversen_ambient'][:3]*(ORNL_Iversen_2012['bot'][:3]-ORNL_Iversen_2012['top'][:3])/100).sum(keepdims=True)
iversen_elev=(ORNL_Iversen_2012['totalC_Iversen_elev'][:3]*(ORNL_Iversen_2012['bot'][:3]-ORNL_Iversen_2012['top'][:3])/100).sum(keepdims=True)
iversen_amb_err=np.sqrt(((ORNL_Iversen_2012['totalC_Iversen_ambient_error'][:3]*(ORNL_Iversen_2012['bot'][:3]-ORNL_Iversen_2012['top'][:3])/100)**2).sum(keepdims=True))
iversen_elev_err=np.sqrt(((ORNL_Iversen_2012['totalC_Iversen_elev_error'][:3]*(ORNL_Iversen_2012['bot'][:3]-ORNL_Iversen_2012['top'][:3])/100)**2).sum(keepdims=True))
# From Julie's email 2021-03-10. She only said the E-A difference, not mean, so I am faking the ambient mean as being the same as Colleen's
jastrow_year=[1997,2002]
jastrow_amb=iversen_amb+np.zeros(2)
jastrow_elev=jastrow_amb+np.array([0.5,0.65])
jastrow_amb_err=np.zeros(2)+0.1
jastrow_elev_err=np.zeros(2)+0.1
# It looks very different when we use the spreadsheet values, actually there is a negative change from 1997-2002 in elev-amb
obs_SOC={'ORNL':pandas.DataFrame({'data_amb':np.concatenate((ORNL_Jastrow_spreadsheet['soilC_30cm_amb']*1e-3,iversen_amb)),'data_elev':np.concatenate((ORNL_Jastrow_spreadsheet['soilC_30cm_elev']*1e-3,iversen_elev)),
        'err_amb':np.concatenate((ORNL_Jastrow_spreadsheet['soilC_30cm_amb_err']*1e-3,iversen_amb_err)),
        'err_elev':np.concatenate((ORNL_Jastrow_spreadsheet['soilC_30cm_elev_err']*1e-3,iversen_elev_err)),
        'year':np.concatenate((jastrow_year,np.atleast_1d(ORNL_Iversen_2012['collected_date']))),
        })}

# Duke measured soil + litter C
axnum=sites.index('DUKE')
lichter_soillitter_amb=(Duke_Lichter_2005['soilC_30cm_ambient']+Duke_Lichter_2008['forestfloorC_ambient'][:3])*1e-3
lichter_soillitter_elev=(Duke_Lichter_2005['soilC_30cm_elev']+Duke_Lichter_2008['forestfloorC_elev'][:3])*1e-3
lichter_soillitter_amb=np.concatenate([lichter_soillitter_amb,np.atleast_1d(Duke_Lichter_2008['forestfloorC_ambient'][3]+Duke_Lichter_2008['soilC_25cm_ambient']*30/25)*1e-3])
lichter_soillitter_elev=np.concatenate([lichter_soillitter_elev,np.atleast_1d(Duke_Lichter_2008['forestfloorC_elev'][3]+Duke_Lichter_2008['soilC_25cm_elev']*30/25)*1e-3])
obs_SOC['DUKE']=pandas.DataFrame({'data_amb':lichter_soillitter_amb,'data_elev':lichter_soillitter_elev,
                                  'err_amb':np.concatenate([(Duke_Lichter_2005['soilC_30cm_ambient_err']**2+100**2)**0.5,np.atleast_1d(100**2+Duke_Lichter_2008['soilC_25cm_err_amb']**2)**0.5])*1e-3,
                                  'err_elev':np.concatenate([(Duke_Lichter_2005['soilC_30cm_elev_err']**2+100**2)**0.5,np.atleast_1d(100**2+Duke_Lichter_2008['soilC_25cm_err_elev']**2)**0.5])*1e-3,
                                  'year':Duke_Lichter_2008['forestfloor_years']})

# Subtracting 30-60cm from 2002 from the 100 cm - 60-100cm from 2013. Prob some error there but they didn't report 0-30
# Could add some points from Carney paper
KSCO_minsoil=pandas.read_excel('../Data/SICO2_FL_Soil_C_N_15N_mineral_CPOM_density_fractions.xlsx',
                                sheet_name='Mineral Soil, 1996-2007',skipfooter=17,usecols='A:D,F,J:M,O:P',
                                na_values='missing').dropna(subset=['gC/m2'])

depthbounds=KSCO_minsoil['Depth'].str.strip(' cm').str.split('-',expand=True).mask(KSCO_minsoil['Depth'].str.contains('<|>')).astype(float)
KSCO_minsoil['maxdepth']=depthbounds[1]
KSCO_minsoil=KSCO_minsoil[KSCO_minsoil['maxdepth']<=30]

g=KSCO_minsoil[KSCO_minsoil['maxdepth']<=30].groupby(['Date','Plot','CO2'])
KSCO_minsoil_C=pandas.DataFrame({'maxdepth':g['maxdepth'].max(),'SOC':g['gC/m2'].sum()*1e-3}).groupby(['Date','CO2']).mean()
KSCO_minsoil_C['SOC_err']=g['gC/m2'].sum().groupby(['Date','CO2']).sem()*1e-3
KSCO_minsoil_C=KSCO_minsoil_C.reset_index()
KSCO_minsoil_C['year']=[d.year+(d.month-1)/12 for d in KSCO_minsoil_C['Date']]

KSCO_minsoil_C['SOC_depthcorr']=KSCO_minsoil_C['SOC']*15/KSCO_minsoil_C['maxdepth']
KSCO_minsoil_C['SOC_err_depthcorr']=KSCO_minsoil_C['SOC_err']*15/KSCO_minsoil_C['maxdepth']


# obs_SOC['KSCO']=pandas.DataFrame({'data_amb':np.array([KSCO_Langley_2009['soilC_30cm_amb'],KSCO_Hungate_2013['soilC_100cm_amb']-KSCO_Hungate_2013['soilC_60_100_amb']-KSCO_Langley_2009['soilC_30_60cm_amb']+KSCO_Hungate_2013['litterlayer_amb']])*1e-3,
#              'data_elev':np.array([KSCO_Langley_2009['soilC_30cm_elev'],KSCO_Hungate_2013['soilC_100cm_elev']-KSCO_Hungate_2013['soilC_60_100_elev']-KSCO_Langley_2009['soilC_30_60cm_elev']+KSCO_Hungate_2013['litterlayer_elev']])*1e-3,
#              'year':[KSCO_Langley_2009['year'],KSCO_Hungate_2013['year']]})

obs_SOC['KSCO']=pandas.merge(KSCO_minsoil_C.groupby('CO2').get_group('A').rename(columns={'SOC_depthcorr':'data','SOC_err_depthcorr':'err'}),
                             KSCO_minsoil_C.groupby('CO2').get_group('E').rename(columns={'SOC_depthcorr':'data','SOC_err_depthcorr':'err'}),
                             on=['Date','maxdepth','year'],suffixes=('_amb','_elev'))
obs_SOC['KSCO']=obs_SOC['KSCO'].drop(columns=['CO2_amb','CO2_elev']).groupby(obs_SOC['KSCO']['year'].astype(int)).mean().drop(columns='year').reset_index()

obs_SOC['RHIN']=pandas.concat([pandas.DataFrame(RHIN_Dickson_2000,index=[0]).rename(columns={'SOC_amb':'data_amb','SOC_elev':'data_elev','SOC_amb_err':'err_amb','SOC_elev_err':'err_elev'}),
    pandas.DataFrame({'data_amb':(RHIN_Hofmockel_2011['cPOM_amb']+RHIN_Hofmockel_2011['fPOM_amb']+RHIN_Hofmockel_2011['MAOM_amb'])*1e-3,
            'data_elev':(RHIN_Hofmockel_2011['cPOM_elev']+RHIN_Hofmockel_2011['fPOM_elev']+RHIN_Hofmockel_2011['MAOM_elev'])*1e-3,
            'err_amb':np.zeros(len(RHIN_Hofmockel_2011['year']))+0.3,'err_elev':np.zeros(len(RHIN_Hofmockel_2011['year']))+0.3,
            'year':RHIN_Hofmockel_2011['year']})]
    ,ignore_index=True)



obs_SOC['NDFF']=pandas.DataFrame({'year':np.atleast_1d(NDFF_Evans_2014['year']),'data_amb':np.atleast_1d(NDFF_Evans_2014['SOC_amb']),'err_amb':np.atleast_1d(NDFF_Evans_2014['SOC_amb_err']),'data_elev':np.atleast_1d(NDFF_Evans_2014['SOC_elev']),'err_elev':np.atleast_1d(NDFF_Evans_2014['SOC_elev_err'])})

# Can't find bulk density anywhere for PHACE. Estimating at 1.4 g/cm3 based on similar soils
# ROMANCE database (Terrer) has values of ~2500 which appears to assumed BD is 1.0
obs_SOC['PHAC']=pandas.DataFrame({'year':PHAC_Carrillo_2018['year'],'data_amb':PHAC_Carrillo_2018['pctC_amb']/100*1.4*15*100**2*1e-3,
                                  'data_elev':PHAC_Carrillo_2018['pctC_elev']/100*1.4*15*100**2*1e-3,
                                  'err_amb':(np.zeros(len(PHAC_Carrillo_2018['pctC_amb']))+0.1)/100*1.4*15*100**2*1e-3,
                                  'err_elev':(np.zeros(len(PHAC_Carrillo_2018['pctC_amb']))+0.1)/100*1.4*15*100**2*1e-3,
                                  })

obs_litter={'DUKE':pandas.DataFrame({'year':Duke_Finzi_2006['years'],'data_amb':Duke_Finzi_2006['biomass_turnover_ambient'],'data_elev':Duke_Finzi_2006['biomass_turnover_elev']})}
obs_litter['KSCO']=pandas.DataFrame({'year':KSCO_Hungate_2006['year'],'data_amb':KSCO_Hungate_2006['litterfall_amb'],'data_elev':KSCO_Hungate_2006['litterfall_elev']})
obs_litter['RHIN']=pandas.DataFrame({'year':RHIN_Talhelm_2012['year'],'data_amb':(RHIN_Talhelm_2012['aspen_birch_litter_amb']+RHIN_Talhelm_2012['aspen_maple_litter_amb']+RHIN_Talhelm_2012['aspen_litter_amb'])/3,
                'data_elev':(RHIN_Talhelm_2012['aspen_birch_litter_elev']+RHIN_Talhelm_2012['aspen_maple_litter_elev']+RHIN_Talhelm_2012['aspen_litter_elev'])/3,})
obs_litter['ORNL']=pandas.DataFrame({'year':ORNL_rootdata['year'],'data_amb':(ORNL_NPP_data['leaflitter_amb']+ORNL_rootdata['mortality_amb']).dropna(),'data_elev':(ORNL_NPP_data['leaflitter_elev']+ORNL_rootdata['mortality_elev']).dropna(),
                    'err_amb':np.sqrt(ORNL_NPP_data['leaflitter_amb_err']**2+ORNL_rootdata['mortality_amb_err']**2).dropna(),'err_elev':np.sqrt(ORNL_NPP_data['leaflitter_elev_err']**2+ORNL_rootdata['mortality_elev_err']**2).dropna()})

# For PHACE, assuming AG biomass turns over every year and roots turn over every 1.5 years (should try to find actual data for that)
# Didn't see plant tissue %C reported, assuming 40% for now
obs_litter['PHAC']=pandas.DataFrame({'year':PHAC_Mueller_2016['year'][:-1],
    'data_amb':PHAC_Mueller_2016['AGB_amb'][:-1]*0.4+PHAC_Mueller_2016['rootbiomass_amb']*0.4/1.5,
    'data_elev':PHAC_Mueller_2016['AGB_elev'][:-1]*0.4+PHAC_Mueller_2016['rootbiomass_elev']*0.4/1.5,
})


def plot_sites(var,varname,units='g C m$^{-2}$',factor=1.0,ftot=None,fchange=None,cumsum=False,percentdiff=False,obs=None,corrected_obs=True,only_sites=None):
    if ftot is None:
        ftot,axs_tot=plt.subplots(2,3,num='SOC total',clear=True,figsize=(11,6))

    if fchange is None:
        fchange,axs_change=plt.subplots(2,3,num='SOC change',clear=True,figsize=(11,6))

    if isinstance(var,str):
        data=data_annual[var]
    else:
        data=var

    for num in range(len(sites)):
        ax=ftot.axes[num]
        ax_change=fchange.axes[num]
        for modnum,mod in enumerate(models):
            if cumsum:
                data_amb=data.loc[sites[num],'AMB',mod].cumsum()
                data_elev=data.loc[sites[num],'ELE',mod].cumsum()
            else:
                data_amb=data.loc[sites[num],'AMB',mod]
                data_elev=data.loc[sites[num],'ELE',mod]
            # h=ax.plot(year[amb],data_amb*factor,'--',label=mod)
            # ax.plot(year[elev],data_elev*factor,'-',c=h[0].get_color())
            h=ax.bar(modnum,data_amb.iloc[-1]*factor,color=mod_colors[modnum],width=0.4,label=mod,align='edge')
            ax.bar(modnum+0.4,data_elev.iloc[-1]*factor,color=mod_colors[modnum],hatch='//',edgecolor='k',width=0.4,align='edge')

            startyear=data_amb.index[0]
            year=data_amb.index-startyear
            if percentdiff:
                ax_change.plot(year,(data_elev.values-data_amb.values)/data_amb.values*100,label=mod,c=mod_colors[modnum])
                ax_change.set_ylabel('%s difference (%s)'%(varname,'%'))

            else:
                ax_change.plot(year,(data_elev.values-data_amb.values)*factor,label=mod,c=mod_colors[modnum])
                ax_change.set_ylabel('%s difference (%s)'%(varname,units))

        if obs is not None and sites[num] in obs:
            obs_df=pandas.DataFrame(obs[sites[num]])
            if len(np.atleast_1d(obs_df['data_amb']))>0:
                ax.axhline(np.atleast_1d(obs_df['data_amb'])[-1],ls='--',c='k')
                if 'err_elev' in obs_df and obs_df['err_elev'].any():
                    ax.axhspan(np.atleast_1d(obs_df['data_amb'])[-1]-np.atleast_1d(obs_df['err_amb'])[-1]/2,np.atleast_1d(obs_df['data_amb'])[-1]+np.atleast_1d(obs_df['err_amb'])[-1]/2,
                               facecolor='0.5',alpha=0.25,edgecolor='None')
                    ax.axhspan(np.atleast_1d(obs_df['data_elev'])[-1]-np.atleast_1d(obs_df['err_elev'])[-1]/2,np.atleast_1d(obs_df['data_elev'])[-1]+np.atleast_1d(obs_df['err_elev'])[-1]/2,
                               facecolor='0.5',alpha=0.25,edgecolor='None')
            if len(np.atleast_1d(obs_df['data_elev']))>0:
                ax.axhline(np.atleast_1d(obs_df['data_elev'])[-1],ls='-',c='k')
            if 'err_elev' not in obs_df or not obs_df['err_elev'].any():
                if percentdiff:
                    ax_change.plot(obs_df['year']-startyear,(obs_df['data_elev']-obs_df['data_amb'])/obs_df['data_amb']*100,c='k',marker='o',label='Obs')
                    if len(obs_df.dropna(subset=['data_elev','data_amb'])['year'])>1 and corrected_obs and obs_df.dropna(subset=['data_elev','data_amb'])['year'].min()<=data_amb.index.min():
                        ax_change.plot(obs_df['year']-startyear,(obs_df['data_elev']-obs_df['data_amb'])/obs_df['data_amb']*100-((obs_df['data_elev']-obs_df['data_amb'])/obs_df['data_amb']*100).iloc[0],mec='k',mfc='w',marker='o',ls='--',c='k',label='Obs minus first year')
                else:
                    ax_change.plot(obs_df['year']-startyear,obs_df['data_elev']-obs_df['data_amb'],c='k',marker='o',mfc='w',mec='k',label='Obs',ls='--')
                    if len(obs_df.dropna(subset=['data_elev','data_amb'])['year'])>1 and corrected_obs and obs_df.dropna(subset=['data_elev','data_amb'])['year'].min()<=data_amb.index.min():
                        ax_change.plot(obs_df['year']-startyear,obs_df['data_elev']-obs_df['data_amb']-(obs_df['data_elev']-obs_df['data_amb']).iloc[0],mec='k',mfc='k',marker='o',ls='-',c='k',label='Obs minus first year')

            else:
                marker='o'
                if percentdiff:
                    yerr=np.sqrt((obs_df['err_elev']/obs_df['data_elev'])**2+(obs_df['err_amb']/obs_df['data_amb'])**2)*100
                    ax_change.errorbar(obs_df['year']-startyear,(obs_df['data_elev']-obs_df['data_amb'])/obs_df['data_amb']*100,c='k',yerr=yerr,capsize=1.5,marker=marker)
                    if len(obs_df.dropna(subset=['data_elev','data_amb'])['year'])>1 and corrected_obs and obs_df.dropna(subset=['data_elev','data_amb'])['year'].min()<=data_amb.index.min():
                        ax_change.errorbar(obs_df['year']-startyear,(obs_df['data_elev']-obs_df['data_amb'])/obs_df['data_amb']*100-((obs_df['data_elev']-obs_df['data_amb'])/obs_df['data_amb']*100).iloc[0],c='k',mfc='w',ls='--',yerr=yerr,capsize=1.5,marker=marker)
                else:
                    yerr=np.sqrt(obs_df['err_elev']**2+obs_df['err_amb']**2)
                    ax_change.plot(obs_df['year']-startyear,obs_df['data_elev']-obs_df['data_amb'],c='0.25',marker=marker,ls='--',mfc='w',mec='0.25',label='Observed')
                    if len(obs_df['year'])>1:
                        ax_change.fill_between(obs_df['year']-startyear,obs_df['data_elev']-obs_df['data_amb']-yerr/2,obs_df['data_elev']-obs_df['data_amb']+yerr/2,edgecolor='None',facecolor='0.75',alpha=0.25)
                    elif len(obs_df['year'])==1:
                        ax_change.fill_between([obs_df['year'].item()-startyear-0.5,obs_df['year'].item()+0.5],obs_df['data_elev']-obs_df['data_amb']-yerr/2,obs_df['data_elev']-obs_df['data_amb']+yerr/2,edgecolor='None',facecolor='0.75',alpha=0.25)
                    if len(obs_df.dropna(subset=['data_elev','data_amb'])['year'])>1 and corrected_obs and obs_df.dropna(subset=['data_elev','data_amb'])['year'].min()<=data_amb.index.min():
                        ax_change.plot(obs_df['year']-startyear,obs_df['data_elev']-obs_df['data_amb']-(obs_df['data_elev']-obs_df['data_amb']).iloc[0],c='k',marker=marker,mfc='k',ls='-',label='Observed (t$_0$ adj.)')
                        ax_change.fill_between(obs_df['year']-startyear,obs_df['data_elev']-obs_df['data_amb']-(obs_df['data_elev']-obs_df['data_amb']).iloc[0]-yerr/2,
                                                obs_df['data_elev']-obs_df['data_amb']-(obs_df['data_elev']-obs_df['data_amb']).iloc[0]+yerr/2,edgecolor='None',facecolor='0.5',alpha=0.25)



        ax.set_xlabel('Model')
        ax.set_ylabel('%s (%s)'%(varname,units))
        ax_change.set_xlabel('Year')
        
        ax.set_title(sitenames[sites[num]])
        ax_change.set_title(sitenames[sites[num]])
        ax.set_xticks(np.arange(len(models))+0.4)
        ax.set_xticklabels([modelnames[m] for m in models],rotation=90,ha='center')
        ax_change.axhline(0,ls='--',lw=0.6,c='k')
        minyear=data.loc[sites[num]].index.get_level_values('YEAR').min()
        maxyear=data.loc[sites[num]].index.get_level_values('YEAR').max()
        if obs is not None and sites[num] in obs and len(obs[sites[num]])>0:
            minyear=min(minyear,np.atleast_1d(obs[sites[num]]['year']).min())
            maxyear=max(maxyear,np.atleast_1d(obs[sites[num]]['year']).max())
        ax_change.set_xticks(np.arange(minyear-startyear,maxyear+1-startyear,2))

    fchange.axes[0].legend(fontsize='small',ncol=3)

    ftot.axes[0].legend(fontsize='small',ncol=1,handles=ftot.axes[0].patches[:2]+ftot.axes[0].lines,labels=['Ambient CO$_2$','Elevated CO$_2$','Ambient CO$_2$ (obs)','Elevated CO$_2$ (obs)'])    
    # ftot.tight_layout()
    # fchange.tight_layout()

    return ftot,fchange



if __name__=='__main__':
    data_annual=pandas.read_csv('../Data/annual.csv',skipinitialspace=True).set_index(['site','co2','model','YEAR']).sort_index()

    # model=data_annual['model']
    # year=data_annual['YEAR']
    # site=data_annual['site']
    # co2=data_annual['co2']
    # SOC=data_annual['CSOIL']

    
    figdims=(11,6)

    plot_sites('CSOIL','SOC',factor=1e-3,units='kg C m$^{-2}$',obs=obs_SOC)

    # markers=['o','s','*','^','x','>']
    markers=['o','+','^','x','D','s']
    f,ax=plt.subplots(num='CSOIL bias by model',ncols=2,clear=True)
    for modnum,mod in enumerate(models):
        for sitenum,site in enumerate(sites):
            ax[0].plot(modnum+sitenum*0.05-.05*len(sites)/2,
                    data_annual['CSOIL'].loc[site,'AMB',mod].iloc[-1]*1e-3-np.atleast_1d(pandas.DataFrame(obs_SOC[site])['data_amb'])[-1],
                    color=mod_colors[modnum],marker=markers[sitenum],ls='None',ms=7)
        meanbias=data_annual['CSOIL'].loc[:,'AMB',mod].reset_index().groupby('site').last()['CSOIL'].mean()*1e-3-np.mean([np.atleast_1d(obs_SOC[site]['data_amb'])[-1] for site in sites])
        ax[0].plot([modnum-0.4,modnum+0.4],[meanbias,meanbias],'-',lw=2.0,color=mod_colors[modnum])

        for sitenum,site in enumerate(sites):
            ax[1].plot(modnum+sitenum*0.05-.05*len(sites)/2,
                    (data_annual['CSOIL'].loc[site,'AMB',mod].iloc[-1]*1e-3-np.atleast_1d(pandas.DataFrame(obs_SOC[site])['data_amb'])[-1])/np.atleast_1d(pandas.DataFrame(obs_SOC[site])['data_amb'])[-1]*100,
                    color=mod_colors[modnum],marker=markers[sitenum],ls='None',ms=7)

        meanbias=np.array([data_annual['CSOIL'].loc[site,'AMB',mod].iloc[-1]*1e-3-np.atleast_1d(pandas.DataFrame(obs_SOC[site])['data_amb'])[-1] for site in sites]).mean()/np.array([np.atleast_1d(pandas.DataFrame(obs_SOC[site])['data_amb'])[-1] for site in sites]).mean()*100
        ax[1].plot([modnum-0.4,modnum+0.4],[meanbias,meanbias],'-',lw=2.0,color=mod_colors[modnum])

    ax[0].axhline(0.0,c='k',ls=':',lw=0.5)
    ax[0].set_xticks(np.arange(len(models)))
    ax[0].set_xticklabels([modelnames[m] for m in models],rotation=90,ha='center')
    ax[0].set(ylabel='Model SOC bias (kg C m$^{-2}$)')
    ax[0].set_title('Model bias')
    ax[1].set_title('Model percent bias')
    ax[1].axhline(0.0,c='k',ls=':',lw=0.5)
    ax[1].set_xticks(np.arange(len(models)))
    ax[1].set_xticklabels([modelnames[m] for m in models],rotation=90,ha='center')
    ax[1].set(ylabel='Model SOC bias (%)')
    ax[0].legend(labels=[sitenames[site] for site in sites]+['Mean'])
    ax[0].set_title('(a)',loc='left')
    ax[1].set_title('(b)',loc='left')
    
    soil_litter=data_annual['CSOIL'].fillna(0.0)+data_annual['CFLIT'].fillna(0.0)+data_annual['CCLITB'].fillna(0.0)
    f,axs=plt.subplots(2,3,num='Soil plus litter',clear=True,figsize=figdims)
    f2,axs2=plt.subplots(2,3,num='Soil plus litter diff',clear=True,figsize=figdims)

    elev_amb_soillitter_ratio=soil_litter.reset_index().groupby(['site','co2','model']).last()[0][:,'ELE']/soil_litter.reset_index().groupby(['site','co2','model']).last()[0][:,'AMB'][:]

    plot_sites(soil_litter,'SOC',units='kg C m$^{-2}$',factor=1e-3,ftot=f,fchange=f2,obs=obs_SOC)
    for ax in f2.axes:
        ax.set_ylim(-1,1.6)
        ax.set_xlim((-1.2,11.2))
        ax.set_xticks(np.arange(-1,12))
        ax.set_xlabel('Year of treatment')
    for ax in f.axes:
        ax.set_ylim(0.1,17)
        ax.set_yscale('linear')

    f.axes[1].text(1.0,17.5,f"{soil_litter.loc['DUKE','AMB','CLM5'].iloc[-1]*1e-3:1.1f}",ha='right',color=mod_colors[models.index('CLM5')])
    f.axes[1].text(1.8,17.5,f"{soil_litter.loc['DUKE','ELE','CLM5'].iloc[-1]*1e-3:1.1f}",ha='left',color=mod_colors[models.index('CLM5')])
    f.axes[2].text(1.0,17.5,f"{soil_litter.loc['RHIN','AMB','CLM5'].iloc[-1]*1e-3:1.1f}",ha='right',color=mod_colors[models.index('CLM5')])
    f.axes[2].text(1.8,17.5,f"{soil_litter.loc['RHIN','ELE','CLM5'].iloc[-1]*1e-3:1.1f}",ha='left',color=mod_colors[models.index('CLM5')])
    f.axes[4].text(11.0,17.5,f"{soil_litter.loc['PHAC','AMB','SDVM'].iloc[-1]*1e-3:1.1f}",ha='right',color=mod_colors[models.index('SDVM')])
    f.axes[4].text(11.8,17.5,f"{soil_litter.loc['PHAC','ELE','SDVM'].iloc[-1]*1e-3:1.1f}",ha='left',color=mod_colors[models.index('SDVM')])


    litter=data_annual['CLLFALL'].fillna(0.0)+data_annual['CFRLIN'].fillna(0.0)+data_annual['CCRLIN'].fillna(0.0)+data_annual['CWIN'].fillna(0.0)

    # Need to figure a non-steady-state approach to estimate residence time?
    turnover_time=soil_litter/data_annual['RHET'].mask(data_annual['RHET']==0) # Years
    turnover_time_input=soil_litter/litter
    obs_turnover_time={}
    for site in sites:
        if site in obs_SOC and site in obs_litter:
            obslit=obs_litter[site].set_index('year')[['data_amb','data_elev']]*1e-3
            obsSOC=obs_SOC[site].set_index('year')[['data_amb','data_elev']]
            obs_turnover_time[site]=(obsSOC/obslit)
            # Set error using fractional errors of two components combined in quadrature
            if 'err_amb' in obs_SOC[site] and 'err_amb' in obs_litter[site]:
                obs_turnover_time[site]['err_amb']=(obsSOC/obslit)['data_amb']*(((obs_SOC[site].set_index('year')['err_amb']/obs_SOC[site].set_index('year')['data_amb'])**2+(obs_litter[site].set_index('year')['err_amb']/obs_litter[site].set_index('year')['data_amb'])**2))**0.5
                obs_turnover_time[site]['err_elev']=(obsSOC/obslit)['data_elev']*(((obs_SOC[site].set_index('year')['err_elev']/obs_SOC[site].set_index('year')['data_elev'])**2+(obs_litter[site].set_index('year')['err_elev']/obs_litter[site].set_index('year')['data_elev'])**2))**0.5
            obs_turnover_time[site]=obs_turnover_time[site].dropna().reset_index()

    f,axs=plt.subplots(2,3,num='Soil turnover time',clear=True,figsize=figdims)
    f2,axs2=plt.subplots(2,3,num='Soil turnover time diff',clear=True,figsize=figdims)
    plot_sites(turnover_time,'Soil C turnover time','year',percentdiff=True,ftot=f,fchange=f2,obs=obs_turnover_time)

    f,axs=plt.subplots(2,3,num='Soil turnover time (input-based)',clear=True,figsize=figdims)
    f2,axs2=plt.subplots(2,3,num='Soil turnover time (input-based) diff',clear=True,figsize=figdims)
    plot_sites(turnover_time_input,'Soil C turnover time (input-based)','year',percentdiff=True,ftot=f,fchange=f2,obs=obs_turnover_time)


    f,axs=plt.subplots(2,3,num='Litter deposition',clear=True,figsize=figdims)
    f2,axs2=plt.subplots(2,3,num='Litter deposition diff',clear=True,figsize=figdims)
    plot_sites(litter,'Litter deposition','gC m$^{-2}$ year$^{-1}$',percentdiff=False,ftot=f,fchange=f2,obs=obs_litter)



    fig,axs=plt.subplots(1,1,num='SOC vs biomass change',clear=True)
    cm=plt.get_cmap('coolwarm')
    norm=plt.matplotlib.colors.Normalize(-20,20)
    mod_litter_all=[]
    mod_soc_all=[]
    obs_litter_all=[]
    obs_soc_all=[]
    for num in range(len(sites)):
        # ax=fig.add_subplot(2,3,1+num)
        site=sites[num]
        for modnum,mod in enumerate(models):
            amb=(site,'AMB',mod)
            elev=(site,'ELE',mod)
            
            biomass_amb=data_annual['CL'][amb]+data_annual['CW'][amb]+data_annual['CCR'][amb].fillna(0.0)+data_annual['CFR'][amb]+data_annual['TNC'][amb].fillna(0.0)
            biomass_elev=data_annual['CL'][elev]+data_annual['CW'][elev]+data_annual['CCR'][elev].fillna(0.0)+data_annual['CFR'][elev]+data_annual['TNC'][elev].fillna(0.0)
            
            SOC_amb=data_annual['CSOIL'][amb]
            SOC_elev=data_annual['CSOIL'][elev]
            
            h=axs.plot((litter[elev].values/litter[amb].values-1).mean()*100,(soil_litter[elev].values/soil_litter[amb].values-1)[-1]*100,site_markers[num],color=mod_colors[modnum],linestyle='None')
            mod_litter_all.append((litter[elev].values/litter[amb].values-1).mean()*100)
            mod_soc_all.append((soil_litter[elev].values/soil_litter[amb].values-1)[-1]*100)
            # h2=axs[1].plot((litter[elev].values/litter[amb].values-1).mean()*100-(turnover_time[elev]/turnover_time[amb]-1).mean()*100,(soil_litter[elev].values/soil_litter[amb].values-1).mean()*100,site_markers[num],color=cm(norm((turnover_time[elev].values/turnover_time[amb].values-1).mean()*100)),linestyle='None')
            if num==0:
                h[0].set_label(modelnames[mod])
        if site in obs_turnover_time:
            axs.plot((obs_litter[site]['data_elev']/obs_litter[site]['data_amb']-1).mean()*100,
                    (obs_SOC[site]['data_elev']/obs_SOC[site]['data_amb']-1).iloc[-1]*100-(obs_SOC[site]['data_elev']/obs_SOC[site]['data_amb']-1).iloc[0].mean()*100,site_markers[num],
                    mec='k',mfc='None',linestyle='None',ms=8,label=sitenames[site])
            obs_litter_all.append((obs_litter[site]['data_elev']/obs_litter[site]['data_amb']-1).mean()*100)
            obs_soc_all.append((obs_SOC[site]['data_elev']/obs_SOC[site]['data_amb']-1).iloc[-1]*100-(obs_SOC[site]['data_elev']/obs_SOC[site]['data_amb']-1).iloc[0].mean()*100)
        # else:
        #     axs.plot([],[],site_markers[num],mec='k',mfc='None',linestyle='None',ms=10,label=site)

    axs.axhline(0,color='k',ls='--',lw=0.5)
    axs.axvline(0,color='k',ls='--',lw=0.5)

    axs.legend(ncol=2)
    axs.set(title='Change in litter deposition and SOC',xlabel='Litter deposition difference (%)',ylabel='SOC difference (%)')
 
    litter_pctchange_mod=(litter.groupby(['site','co2','model']).mean()[:,'ELE',:]/litter.groupby(['site','co2','model']).mean()[:,'AMB',:]-1)*100
    soc_pctchange_mod=(soil_litter.groupby(['site','co2','model']).last()[:,'ELE',:]/soil_litter.groupby(['site','co2','model']).last()[:,'AMB',:]-1)*100
    pandas.DataFrame({'Litter_percent_change':litter_pctchange_mod,'SOC_percent_change':soc_pctchange_mod}).to_csv('Litter_SOC_change.csv')

    from scipy.stats import linregress
    obs_regress=linregress(obs_litter_all,obs_soc_all)
    mod_regress=linregress(mod_litter_all,mod_soc_all)
    # axs.text(10,60,f'Obs R = {obs_regress.rvalue:1.2f} (p = {obs_regress.pvalue:1.2f})\nMod R = {mod_regress.rvalue:1.2f} (p = {mod_regress.pvalue:1.0e})',fontsize='large')


    fig,axs=plt.subplots(ncols=4,nrows=3,num='Divided by model',clear=True,figsize=(13,8))
    # fig,axs=plt.subplots(ncols=4,nrows=3,num='Divided by model',clear=True,constrained_layout=True)
    fig_1_1_SOC,axs_1_1_SOC=plt.subplots(ncols=4,nrows=3,num='SOC 1-1',clear=True,figsize=(13,8))
    fig_1_1_litter,axs_1_1_litter=plt.subplots(ncols=4,nrows=3,num='Litter 1-1',clear=True,figsize=(13,8))
    fig_1_1_turnover,axs_1_1_turnover=plt.subplots(ncols=4,nrows=3,num='Turnover 1-1',clear=True,figsize=(13,8))

    # fig.set_constrained_layout(True)
    norm=plt.matplotlib.colors.Normalize(-.2,.2)

    # ax=fig.add_subplot(2,3,1+num)
    for modnum,mod in enumerate(models):
        ax=axs.ravel()[modnum]
        means=pandas.DataFrame(columns=['SOC_obs','litter_obs','turnover_obs','SOC_mod','litter_mod','turnover_mod'],index=sites,dtype=float)
        for num in range(len(sites)):
            amb=(sites[num],'AMB',mod)
            elev=(sites[num],'ELE',mod)
            
            biomass_amb=data_annual['CL'][amb]+data_annual['CW'][amb]+data_annual['CCR'][amb].fillna(0.0)+data_annual['CFR'][amb]+data_annual['TNC'][amb].fillna(0.0)
            biomass_elev=data_annual['CL'][elev]+data_annual['CW'][elev]+data_annual['CCR'][elev].fillna(0.0)+data_annual['CFR'][elev]+data_annual['TNC'][elev].fillna(0.0)
            
            SOC_amb=data_annual['CSOIL'][amb]
            SOC_elev=data_annual['CSOIL'][elev]
            
            h=ax.plot((litter[elev].values/litter[amb].values-1)[-1]*100-(litter[elev].values/litter[amb].values-1)[0]*100,(soil_litter[elev].values/soil_litter[amb].values-1)[-1]*100-(soil_litter[elev].values/soil_litter[amb].values-1)[0]*100,site_markers[num],
                            c='C0',linestyle='None',label=sitenames[sites[num]])
            # print(mod,sites[num],np.ma.masked_invalid(turnover_time[elev].values/turnover_time[amb].values-1).mean())
            means['SOC_mod',sites[num]]=((soil_litter[elev].values/soil_litter[amb].values-1)[-1]*100)-((soil_litter[elev].values/soil_litter[amb].values-1)[0]*100)
            means['litter_mod',sites[num]]=((litter[elev].values/litter[amb].values-1)[-1]*100)-((litter[elev].values/litter[amb].values-1)[0]*100)
            means['turnover_mod',sites[num]]=((turnover_time[elev].values/turnover_time[amb].values-1)[-1]*100)#-((turnover_time[elev].values/turnover_time[amb].values-1)[0]*100)


            if sites[num] in obs_SOC and sites[num] in obs_litter:
                obs_SOC_site=obs_SOC[sites[num]]
                obs_litter_site=obs_litter[sites[num]]
                ax.plot((obs_litter_site['data_elev']/obs_litter_site['data_amb']-1).mean()*100-(obs_litter_site['data_elev']/obs_litter_site['data_amb']-1).iloc[0]*100,
                        (obs_SOC_site['data_elev']/obs_SOC_site['data_amb']-1).mean()*100-(obs_SOC_site['data_elev']/obs_SOC_site['data_amb']-1).iloc[0]*100,
                            site_markers[num],c='k',linestyle='None')

            if sites[num] in obs_SOC:
                axs_1_1_SOC.ravel()[modnum].plot((obs_SOC[sites[num]]['data_elev']/obs_SOC[sites[num]]['data_amb']-1).mean()*100-(obs_SOC[sites[num]]['data_elev']/obs_SOC[sites[num]]['data_amb']-1).iloc[0]*100,
                        (soil_litter[elev].values/soil_litter[amb].values-1)[-1]*100-(soil_litter[elev].values/soil_litter[amb].values-1)[0]*100,site_markers[num],c='k',label=sitenames[sites[num]])
                means['SOC_obs',sites[num]]=(obs_SOC[sites[num]]['data_elev']/obs_SOC[sites[num]]['data_amb']-1).mean()*100-(obs_SOC[sites[num]]['data_elev']/obs_SOC[sites[num]]['data_amb']-1).iloc[0]*100
            if sites[num] in obs_litter:
                axs_1_1_litter.ravel()[modnum].plot((obs_litter[sites[num]]['data_elev']/obs_litter[sites[num]]['data_amb']-1).mean()*100-(obs_litter[sites[num]]['data_elev']/obs_litter[sites[num]]['data_amb']-1).iloc[0]*100,
                            (litter[elev].values/litter[amb].values-1)[-1]*100-(litter[elev].values/litter[amb].values-1)[0]*100,site_markers[num],c='k',label=sitenames[sites[num]])
                means['litter_obs',sites[num]]=(obs_litter[sites[num]]['data_elev']/obs_litter[sites[num]]['data_amb']-1).mean()*100-(obs_litter[sites[num]]['data_elev']/obs_litter[sites[num]]['data_amb']-1).iloc[0]*100

            if sites[num] in obs_turnover_time:
                axs_1_1_turnover.ravel()[modnum].plot((obs_turnover_time[sites[num]]['data_elev']/obs_turnover_time[sites[num]]['data_amb']-1).mean()*100,
                            (turnover_time[elev].values/turnover_time[amb].values-1)[-1]*100,site_markers[num],c='k',label=sitenames[sites[num]])
                means['turnover_obs',sites[num]]=(obs_turnover_time[sites[num]]['data_elev']/obs_turnover_time[sites[num]]['data_amb']-1).mean()*100

        r=means['SOC_mod'].corr(means['litter_mod'])
        ax.text(0.95,0.2,f'R = {r:1.2f}',transform=ax.transAxes,ha='right',color='C0')
        r=means['SOC_obs'].corr(means['litter_obs'])
        ax.text(0.95,0.1,f'R = {r:1.2f}',transform=ax.transAxes,ha='right',color='k')



        ax.set_xlabel('Litter deposition difference (%)')
        ax.set_ylabel('SOC difference (%)')
        ax.axhline(0,color='k',ls='--',lw=0.5)
        ax.axvline(0,color='k',ls='--',lw=0.5)
        ax.set_title(modelnames[mod])
        # ax.set_ylim(-4,20)
        if mod=='CLM4':
            ax.legend(title='Sites',fontsize='small')

        axs_1_1_SOC.ravel()[modnum].set_xlabel('Measured SOC diff (%)')
        axs_1_1_SOC.ravel()[modnum].set_ylabel('Modeled SOC diff (%)')
        axs_1_1_SOC.ravel()[modnum].axhline(0,color='k',ls='--',lw=0.5)
        axs_1_1_SOC.ravel()[modnum].axvline(0,color='k',ls='--',lw=0.5)
        axs_1_1_SOC.ravel()[modnum].set_title(modelnames[mod])
        axs_1_1_SOC.ravel()[modnum].axline([0,0],slope=1.0,color='k',linestyle='--')
        axs_1_1_SOC.ravel()[modnum].set_aspect(1.0,adjustable='datalim')
        r=means['SOC_mod'].corr(means['SOC_obs'])
        axs_1_1_SOC.ravel()[modnum].text(0.95,0.2,f'R = {r:1.2f}',transform=axs_1_1_SOC.ravel()[modnum].transAxes,ha='right',color='k')
    
        # ax.set_ylim(-4,20)
        if mod=='CLM4':
            axs_1_1_SOC.ravel()[modnum].legend(title='Sites',fontsize='small')

        axs_1_1_litter.ravel()[modnum].set_xlabel('Measured litter diff (%)')
        axs_1_1_litter.ravel()[modnum].set_ylabel('Modeled litter diff (%)')
        axs_1_1_litter.ravel()[modnum].axhline(0,color='k',ls='--',lw=0.5)
        axs_1_1_litter.ravel()[modnum].axvline(0,color='k',ls='--',lw=0.5)
        axs_1_1_litter.ravel()[modnum].set_title(modelnames[mod])
        axs_1_1_litter.ravel()[modnum].axline([0,0],slope=1.0,color='k',linestyle='--')
        axs_1_1_litter.ravel()[modnum].set_aspect(1.0,adjustable='datalim')
        r=means['litter_obs'].corr(means['litter_mod'])
        axs_1_1_litter.ravel()[modnum].text(0.95,0.2,f'R = {r:1.2f}',transform=axs_1_1_litter.ravel()[modnum].transAxes,ha='right',color='k')
    
        # ax.set_ylim(-4,20)
        if mod=='CLM4':
            axs_1_1_litter.ravel()[modnum].legend(title='Sites',fontsize='small')

        axs_1_1_turnover.ravel()[modnum].set_xlabel('Measured turnover diff (%)')
        axs_1_1_turnover.ravel()[modnum].set_ylabel('Modeled turnover diff (%)')
        axs_1_1_turnover.ravel()[modnum].axhline(0,color='k',ls='--',lw=0.5)
        axs_1_1_turnover.ravel()[modnum].axvline(0,color='k',ls='--',lw=0.5)
        axs_1_1_turnover.ravel()[modnum].set_title(modelnames[mod])
        axs_1_1_turnover.ravel()[modnum].axline([0,0],slope=1.0,color='k',linestyle='--')
        axs_1_1_turnover.ravel()[modnum].set_aspect(1.0,adjustable='datalim')
        r=means['turnover_obs'].corr(means['turnover_mod'])
        axs_1_1_turnover.ravel()[modnum].text(0.95,0.2,f'R = {r:1.2f}',transform=axs_1_1_turnover.ravel()[modnum].transAxes,ha='right',color='k')

    
        # ax.set_ylim(-4,20)
        if mod=='CLM4':
            axs_1_1_turnover.ravel()[modnum].legend(title='Sites',fontsize='small')
    # title(sitenames[sites[num]])
    # tight_layout()
    fig.suptitle('SOC vs Litter change: divided by model')
    fig_1_1_litter.suptitle('Litter change: Models vs observations')
    fig_1_1_SOC.suptitle('SOC change: Models vs observations')
    fig_1_1_turnover.suptitle('SOC turnover change: Models vs observations')

    fchange,axs=plt.subplots(2,3,num='Soil plus litter magnitude',clear=True,figsize=figdims)
    units='kg C m$^{-2}$'
    factor=1e-3
    obs=obs_SOC
    for num in range(len(sites)):
        ax_change=axs.ravel()[num]

        if obs is not None and sites[num] in obs:
            obs_df=pandas.DataFrame(obs[sites[num]])
            if 'err_elev' not in obs_df or not obs_df['err_elev'].any():
                    ax_change.plot(obs_df['year'],obs_df['data_amb'],c='k',marker='o',mfc='k',mec='k',label='Ambient',ls='--')
                    ax_change.plot(obs_df['year'],obs_df['data_elev'],c='k',marker='o',mfc='k',mec='k',label='Elevated',ls='-')

            else:
                marker='o'
                ax_change.errorbar(obs_df['year'],obs_df['data_amb'],yerr=obs_df['err_amb'],c='k',marker=marker,ls='--',mfc='w',label='Ambient')
                ax_change.errorbar(obs_df['year'],obs_df['data_elev'],yerr=obs_df['err_elev'],c='k',marker=marker,ls='-',mfc='k',label='Elevated')

        ax_change.set_xlabel('Year')
        ax_change.set_ylabel('SOC stock (kg C m${-2}$)')
        
        ax_change.set_title(sitenames[sites[num]])
        ax_change.axhline(0,ls='--',lw=0.6,c='k')
        minyear=1995
        maxyear=2009
        if sites[num]=='PHAC':
            minyear=2004
            maxyear=2014
        if obs is not None and sites[num] in obs and len(obs[sites[num]])>0:
            minyear=min(minyear,np.atleast_1d(obs[sites[num]]['year']).min())
            maxyear=max(maxyear,np.atleast_1d(obs[sites[num]]['year']).max())
        ax_change.set_xticks(np.arange(minyear,maxyear+1,2))
        ax_change.set_xlim(minyear,maxyear)
        

    fchange.axes[0].legend(fontsize='small',ncol=3)



    plt.show()
