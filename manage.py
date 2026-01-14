#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'testServer.settings')
    
    # Load env file
    import dotenv
    dotenv.load_dotenv()

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
        
    if 'runserver' in sys.argv:
        # Check if port is already specified (either as last arg or with host:port)
        has_port = False
        for arg in sys.argv[2:]:
            if arg.startswith('0') or arg.startswith('1') or arg.split(':')[0].replace('.', '').isdigit():
                 has_port = True
                 break
        
        if not has_port:
             port = os.environ.get('PORT', '8000')
             sys.argv.append(port)

    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
