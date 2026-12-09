def game(p1,p2):
         if p1=='s' and p2 =='g':
         return 'p1'
     elif p1=='s' and p2=='k':
         return 'p2'
     elif p1 =='k' and p2=='s':
         return 'p1'

     elif p1 =='k' and p2 == 'g':
         return 'p2'

     elif p1 =='g' and p2=='s':
         return 'p2'
     elif p1 =='g' and p2 =='k':
         return 'p1'
     elif p1==p2:
         return 'm'
     else:
         return 'type error'
     
game('s', 'g')