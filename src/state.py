"""State management classes"""
from datetime import datetime
from config.constants import MAX_NAME_LENGTH, MIN_DISKS, DiskState
from src.utils import is_power_of_two, validate_port

class UserInfo:
    """Information about a registered user"""
    
    def __init__(self, user_name, ip_address, m_port, c_port):
        self.user_name = user_name
        self.ip_address = ip_address
        self.m_port = m_port
        self.c_port = c_port
        self.registered_at = datetime.now()
    
    def to_dict(self):
        return {
            "user_name": self.user_name,
            "ip_address": self.ip_address,
            "m_port": self.m_port,
            "c_port": self.c_port,
            "registered_at": self.registered_at.isoformat()
        }

class DiskInfo:
    """Information about a registered disk"""
    
    def __init__(self, disk_name, ip_address, m_port, c_port):
        self.disk_name = disk_name
        self.ip_address = ip_address
        self.m_port = m_port
        self.c_port = c_port
        self.state = DiskState.FREE
        self.dss_name = None
        self.registered_at = datetime.now()
    
    def to_dict(self):
        return {
            "disk_name": self.disk_name,
            "ip_address": self.ip_address,
            "m_port": self.m_port,
            "c_port": self.c_port,
            "state": self.state,
            "dss_name": self.dss_name,
            "registered_at": self.registered_at.isoformat()
        }

class DSSConfig:
    """DSS configuration"""
    
    def __init__(self, dss_name, n, striping_unit):
        self.dss_name = dss_name
        self.n = n
        self.striping_unit = striping_unit
        self.disks = [] 
        self.created_at = datetime.now()
    
    def to_dict(self):
        return {
            "dss_name": self.dss_name,
            "n": self.n,
            "striping_unit": self.striping_unit,
            "disks": [disk.to_dict() for disk in self.disks],
            "created_at": self.created_at.isoformat()
        }

class ManagerState:
    """Manager's global state"""
    
    def __init__(self):
        self.users = {}
        self.disks = {}
        self.dss_configs = {}
        self.used_ports = set()
    
    def is_valid_name(self, name):
        """Check if name is valid (alphanumeric and within length limit)"""
        return (len(name) <= MAX_NAME_LENGTH and 
                name.isalnum() and 
                len(name) > 0)
    
    def validate_user_registration(self, user_name, ip_address, m_port, c_port):
        """Validate user registration parameters"""
        errors = []
        
        if not self.is_valid_name(user_name):
            errors.append(f"User name must be alphanumeric and <= {MAX_NAME_LENGTH} chars")
        
        if user_name in self.users:
            errors.append(f"User '{user_name}' already registered")
        
        if not validate_port(m_port, self.used_ports):
            errors.append(f"Management port {m_port} invalid or already used")
        
        if not validate_port(c_port, self.used_ports):
            errors.append(f"Command port {c_port} invalid or already used")
        
        return errors
    
    def validate_disk_registration(self, disk_name, ip_address, m_port, c_port):
        """Validate disk registration parameters"""
        errors = []
        
        if not self.is_valid_name(disk_name):
            errors.append(f"Disk name must be alphanumeric and <= {MAX_NAME_LENGTH} chars")
        
        if disk_name in self.disks:
            errors.append(f"Disk '{disk_name}' already registered")
        
        if not validate_port(m_port, self.used_ports):
            errors.append