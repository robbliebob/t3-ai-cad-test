#!/usr/bin/env python3
"""Reference estimates only. Not a substitute for vendor specs or engineering review."""
import argparse, math, json
G=9.80665
def chain(teeth1,teeth2,pitch_mm,center_mm):
 if min(teeth1,teeth2,pitch_mm,center_mm)<=0: raise ValueError('all inputs must be positive')
 x=center_mm/pitch_mm
 links=2*x+(teeth1+teeth2)/2+(teeth2-teeth1)**2/(4*math.pi**2*x)
 return {'approx_links':round(links,3),'nearest_even_links':2*round(links/2),'approx_pitch_length_mm':round(links*pitch_mm,2),'note':'Approximation only; confirm chain geometry and tensioner adjustment.'}
def belt(d1_mm,d2_mm,center_mm):
 if min(d1_mm,d2_mm,center_mm)<=0: raise ValueError('all inputs must be positive')
 if center_mm <= abs(d2_mm-d1_mm)/2: raise ValueError('center distance too small for open belt geometry')
 length=2*center_mm+math.pi*(d1_mm+d2_mm)/2+(d2_mm-d1_mm)**2/(4*center_mm)
 return {'approx_pitch_length_mm':round(length,2),'note':'Uses pitch diameters; select stocked belt with matching profile, pitch, width and tensioning.'}
def elevator(mass_kg,accel_m_s2,drum_radius_mm,efficiency,mechanical_advantage):
 if min(mass_kg,drum_radius_mm,efficiency,mechanical_advantage)<=0 or efficiency>1: raise ValueError('invalid inputs')
 force=mass_kg*(G+accel_m_s2)
 if force<0: raise ValueError('downward acceleration exceeds gravity; check model')
 return {'ideal_load_force_N':round(force,3),'estimated_drum_torque_Nm':round(force*(drum_radius_mm/1000)/(efficiency*mechanical_advantage),3),'note':'Excludes friction, stage geometry, dynamic impacts and motor curve; verify reeving mechanical advantage.'}
def main():
 p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='mode',required=True)
 c=sub.add_parser('chain');c.add_argument('--teeth1',type=int,required=True);c.add_argument('--teeth2',type=int,required=True);c.add_argument('--pitch-mm',type=float,required=True);c.add_argument('--center-mm',type=float,required=True)
 b=sub.add_parser('belt');b.add_argument('--pitch-d1-mm',type=float,required=True);b.add_argument('--pitch-d2-mm',type=float,required=True);b.add_argument('--center-mm',type=float,required=True)
 e=sub.add_parser('elevator');e.add_argument('--mass-kg',type=float,required=True);e.add_argument('--accel-m-s2',type=float,default=0);e.add_argument('--drum-radius-mm',type=float,required=True);e.add_argument('--efficiency',type=float,default=0.8);e.add_argument('--mechanical-advantage',type=float,default=1)
 a=p.parse_args()
 try:
  if a.mode=='chain': result=chain(a.teeth1,a.teeth2,a.pitch_mm,a.center_mm)
  elif a.mode=='belt': result=belt(a.pitch_d1_mm,a.pitch_d2_mm,a.center_mm)
  else: result=elevator(a.mass_kg,a.accel_m_s2,a.drum_radius_mm,a.efficiency,a.mechanical_advantage)
 except ValueError as ex: p.error(str(ex))
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
