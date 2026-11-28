d, m, y = map(int, input().split())
if 1<=y<=9998:
  match m: 
    case 1|3|5|7|8|10|12:
      if 1<=d<=30: d=d+1
      elif d==31:
        d=1
        if m==12: 
          m=1
          y=y+1
        else: m=m+1
    case 4|6|9|11:
      if 1<=d<=29: d=d+1
      elif d==30:
        d=1
        m=m+1
    case 2:
      if ((y%400==0) or (y%4==0 and y%100)):
        if 1<=d<=28: d=d+1
        elif d==29:
          d=1
          m=m+1
      else:
        if 1<=d<=27: d=d+1
        elif d==28:
          d=1
          m=m+1 
print(f'{d:02d}/{m:02d}/{y:04d}')