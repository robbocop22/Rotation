import numpy as np


def rot_x(x, y, z, theta):
    '''
    Rota un punto alrededor del eje X

    Parameters:
        x (float): valor eje X
        y (float): valor eje Y
        z (float): valor eje Z
        theta (float): ángulo en radianes

    Returns:
        np.ndarray: Coordenadas después de la rotación 
    '''
    p = np.array([x, y, z])
    R = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta),  np.cos(theta)]
    ])
    return R @ p

def rot_y(x, y, z, theta):
    '''
    Rota un punto alrededor del eje Y

    Parameters:
        x (float): valor eje X
        y (float): valor eje Y
        z (float): valor eje Z
        theta (float): ángulo en radianes
    Returns:
        np.ndarray: Coordenadas después de la rotación 
    '''
    p = np.array([x, y, z])
    R = np.array([
        [ np.cos(theta), 0, np.sin(theta)],
        [ 0,             1, 0            ],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    return R @ p

def rot_z(x, y, z, theta):
    '''
    Rota un punto alrededor del eje Z

    Parameters:
        x (float): valor eje X
        y (float): valor eje Y
        z (float): valor eje Z
        theta (float): ángulo en radianes
        
    Returns:
        np.ndarray: Coordenadas después de la rotación 
    '''
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0,              0,             1]
    ])
    return R @ p


def rotar(x, y, z, theta, axis):
    '''
    Wrapper de las funciones: rot_x, rot_y y rot_z.
    Rota un punto alrededor del eje indicado.



    Parameters:
        x (float): valor eje X
        y (float): valor eje Y
        z (float): valor eje Z
        theta (float): ángulo en radianes
        axis : str: eje de rotación 'x', 'y' o 'z'

    Returns:
        np.ndarray: Coordenadas después de la rotación 
    '''
    if axis == 'x':
        return rot_x(x, y, z, theta)
    elif axis == 'y':
        return rot_y(x, y, z, theta)
    elif axis == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("El eje debe ser 'x', 'y' o 'z'")  
