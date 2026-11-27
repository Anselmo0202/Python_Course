velocidade = 67
local_carro = 99

RADAR_1 = 60
LOCAL_1 = 100
RADAR_RANGE = 1

(car_pass_radar1) = velocidade > RADAR_1

if((car_pass_radar1)):
    print("A velocidade do carro passou do radar 1.")

if(local_carro >=  (LOCAL_1 - RADAR_RANGE) and \
   local_carro <= (LOCAL_1 + RADAR_RANGE) and \
    (car_pass_radar1)):
    print("carro foi  multado em radar 1.")