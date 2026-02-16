import pandas
from numpy import arange,array

# ORNL soil C and N (Iversen et al, 2012)
soilC_ORNL_90cm=7.29  # kgC/m2
soilC_ORNL_90cm_error=0.4*0.9
soilN_ORNL_90cm=0.783 # kgN/m2
soilN_ORNL_90cm_error=.04*0.9
soilC_ORNL_unprot_90cm=1.4
soilN_ORNL_unprot_90cm=0.072
soilC_ORNL_prot_90cm=6.03
soilN_ORNL_prot_90cm=0.66
soilC_ORNL_15cm=3.37
soilN_ORNL_15cm=0.21
soilC_ORNL_unprot_15cm=0.93
soilC_ORNL_unprot_15cm_error=((1.1*.05)**2+(0.1*0.1)**2)**0.5
soilN_ORNL_unprot_15cm=0.0445
soilN_ORNL_unprot_15cm_error=((.04*.05)**2+(.01*.1)**2)**0.5
soilC_ORNL_prot_15cm=2.2
soilC_ORNL_prot_15cm_error=((0.9*0.05)**2+(0.6*0.1)**2)**0.5
soilN_ORNL_prot_15cm=0.209
soilN_ORNL_prot_15cm_error=((0.07*0.05)**2+(0.04*0.1)**2)**0.5

top_Iversen=array([0,5,15,30,45,60])
bot_Iversen=array([5,15,30,45,60,90])
totalC_Iversen_ambient=array([30.8,18.3,11.3,5.7,3.4,2.8])
totalC_Iversen_elev=array([36.8,20.1,14.4,7.0,4.2,3.2])
totalN_Iversen_ambient=array([2.29,1.6,1.15,0.75,0.54,0.47])
protC_Iversen_ambient=array([18.5,12.7,10.0,5.8,4.0,3.0])
protN_Iversen_ambient=array([1.6,1.29,1.01,0.67,0.49,0.43])
unprotC_Iversen_ambient=array([11.0,3.8,1.6,0.5,0.4,0.4])
unprotN_Iversen_ambient=array([0.51,0.19,0.08,0.03,0.03,0.03])


# Duke soil C and N (Lichter et al, 2008)
soilC_Duke_100cm=6.408
soilN_Duke_100cm=0.341
forestfloorC_Duke_1996=0.5
forestfloorC_Duke_1996_error=0.1
forestfloorC_Duke_2002=1.0
forestfloorN_Duke_1996=5e-3
forestfloorN_Duke_1996_error=1e-3
forestfloorN_Duke_2002=20e-3
depths_lichter_2008=array([25.0/2,75.0/2,125.0/2,175.0/2,225.0/2,275.0/2])
year_Cstock_lichter_2008=2005
Cstock_gC_m3_lichter_2008_ambient=array([3917,1103,875,514,391,211])/25.0e-2
Cstock_gC_m3_lichter_2008_ambient_error=array([258,19,124,11,50,40])/25.0e-2
Cstock_gC_m3_lichter_2008_elevated=array([4323,1188,875,587,457,365])/25.0e-2
Cstock_gC_m3_lichter_2008_elevated_error=array([719,56,126,74,33,27])/25.0e-2
Nstock_gC_m3_lichter_2008_ambient=array([153,74,68,45,32.9,22.2])/25.0e-2
Nstock_gC_m3_lichter_2008_ambient_error=array([11.3,5.7,4.3,1.4,4.3,4.3])/25.0e-2
Nstock_gC_m3_lichter_2008_elevated=array([161,83.5,76.9,55.0,46.7,38.8])/25.0e-2
Nstock_gC_m3_lichter_2008_elevated_error=array([25,8,4.8,4.8,2.4,2.4])/25.0e-2

#Lichter et al 2005
year_lichter_2005=2002
soilC_Duke_unprot_15cm=1431.4e-3
soilC_Duke_unprot_15cm_error=134.2e-3
soilC_Duke_prot_15cm=0.473+0.370+0.326 # Including fine and coarse iPOM and mineral-associated
soilC_Duke_prot_15cm_error=(38.7**2+42.7**2+62.7**2)**0.5*1e-3
soilN_Duke_unprot_15cm=30.1e-3
soilN_Duke_unprot_15cm_error=3.3e-3
soilN_Duke_prot_15cm=0.0248+0.0233+0.0289
soilN_Duke_prot_15cm_error=(2.8**2+3.1**2+4.6**2)**0.5*1e-3

# Hofmockel et al 2011 SBB. Depth is 20 cm
RHIN_Hofmockel_2011=dict(
    year=array([2003,2004,2007]),
    cPOM_amb=array([458,446,501]),
    cPOM_elev=array([437,457,584]),
    fPOM_amb=array([527,470,509]),
    fPOM_elev=array([546,503,568]),
    MAOM_amb=array([2786,2758,2891]),
    MAOM_elev=array([2989,2893,2842])
)
# Dickson et al 2000. Table A2 says soils were collected to 10 cm depth in 1997
RHIN_Dickson_2000=dict(year=1997,
                       SOC_amb=array([1.79*1.25,1.56*1.16,1.27*1.4]).mean()*0.2*1e3/100,# %C*BD[Mg/m3] -> kg/m2 (assuming 20 cm depth for comparison with Hofmockel even though core was top 10 cm)
                       SOC_elev=array([2.09*1.21,1.46*1.32,1.48*1.38]).mean()*0.2*1e3/100)

# Carney et al PNAS 2007
# 0-10 cm in 2002
KSCO_heavyfrac=146e-3+359e-3
KSCO_lightfrac=1594e-3
KSCO_lightfrac_turnover=13.0 # years
KSCO_heavyfrac_turnover=22.0