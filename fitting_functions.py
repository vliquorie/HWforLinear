def linear(m,x,b):
    return m*x+b
def slope_units (x_units, y_units):
    updatedx_unit = x_units.rstrip('s')
    updatedy_unit = y_units.rstrip ('s')
    return updatedy_unit +"/" + updatedx_unit
def print_equation (m,b,x_units, y_units):
    m_units = slope_units (x_units, y_units)
    updatedy_unit =y_units.rstrip('s')
    print("The equation of the line is: y = " + str(m) + " "+ m_units + " X +" + str(b) + updatedy_unit)
