"""
Entry point for running ZEFIR GUI applications as a module.

Usage:
    python -m zefir potentialflow          # Launch potential flow GUI
    python -m zefir potentialflow --help   # Show potential flow options
    python -m zefir --help                 # Show all available commands
"""

import argparse
import sys
from typing import Dict, Callable


def discover_gui_packages() -> Dict[str, tuple]:
    """
    Discover available GUI packages in zefir.gui.
    
    Returns
    -------
    dict
        Mapping of command names to (parser_func, runner_func) tuples
    """
    guis = {}
    
    try:
        import zefir.gui.potential as potential_gui
        guis["potentialflow"] = (
            potential_gui.get_parser,
            potential_gui.run_from_args
        )
    except (ImportError, AttributeError) as e:
        print(e)
    
    # Future GUI packages can be added here:
    # try:
    #     import zefir.gui.someother as other_gui
    #     guis["someother"] = (
    #         other_gui.get_parser,
    #         other_gui.run_from_args
    #     )
    # except (ImportError, AttributeError):
    #     pass
    
    return guis


def main():
    """Parse arguments and launch the appropriate GUI."""
    # Discover available GUI packages
    guis = discover_gui_packages()
    
    if not guis:
        print("Error: No GUI packages found. Install the GUI dependencies with: pip install 'zefir[gui]'")
        sys.exit(1)
    
    # Create main parser
    parser = argparse.ArgumentParser(
        prog="zefir",
        description="ZEFIR - Potential Flow Visualization Tool"
    )
    
    # Add subparsers for each GUI
    subparsers = parser.add_subparsers(
        dest="command",
        title="available commands",
        description="GUI applications available",
        help="Use '<command> --help' for more information"
    )
    
    # Register each GUI as a subcommand
    for cmd_name, (parser_func, runner_func) in guis.items():
        # Get the GUI-specific parser
        gui_parser = parser_func()
        
        # Create subparser with the GUI's description
        subparser = subparsers.add_parser(
            cmd_name,
            help=gui_parser.description,
            description=gui_parser.description
        )
        
        # Copy arguments from GUI parser to subparser
        for action in gui_parser._actions:
            if action.dest != "help":
                # Skip if nargs is None for store actions (like --fullscreen)
                if action.nargs == 0 and action.option_strings:
                    # This is a store_true/store_false type action
                    subparser.add_argument(
                        *action.option_strings,
                        dest=action.dest,
                        action=action.type.__name__ if action.type else 'store_true',
                        default=action.default,
                        help=action.help
                    )
                else:
                    # Copy the action with its parameters
                    kwargs = {
                        'dest': action.dest,
                        'default': action.default,
                        'help': action.help,
                        'metavar': action.metavar,
                    }
                    
                    if action.option_strings:
                        # Optional argument
                        kwargs['nargs'] = action.nargs
                        kwargs['const'] = action.const
                        kwargs['type'] = action.type
                        kwargs['choices'] = action.choices
                    
                    subparser.add_argument(*action.option_strings, **kwargs)
        
        # Store the runner function for later
        subparser.set_defaults(runner=runner_func)
    
    # Parse arguments
    args = parser.parse_args()
    
    if args.command is None:
        # No command provided, show help
        parser.print_help()
        sys.exit(0)
    
    # Find and run the appropriate GUI
    if hasattr(args, 'runner'):
        try:
            exit_code = args.runner(args)
            sys.exit(exit_code)
        except Exception as e:
            print(f"Error launching GUI: {e}", file=sys.stderr)
            import traceback
            traceback.print_exc()
            sys.exit(1)
    else:
        print(f"Error: Unknown command '{args.command}'", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()