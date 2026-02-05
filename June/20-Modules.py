#Module - Every Python file which has .py extension is a module.
'''
1.User Defined Modules

    The Python files that user writes

2.Built-in Modules

    The modules that come with Python installation

3.External Modules / Third Party Modules

    The modules that do not come with Python installation
    These are developed by some external sources
    Using pip we have to install and use them
'''
#User Defined Modules
'''
1.Incase we want to reuse a user defined module in any other module,
  both the modules should be present in same directory

2.import keyword is used to do this task

Example :-
    In the same folder, create two files
    Define some functions and variables in file-1 using import to get that file-1 into file-2

Different ways to import

1.import everything from module

    import <module_name>

2.import only particular things

    from <module> import <whatever we want>

3.import with aliasing

    Giving some name while importing a module and using with that name only

    import <module> as <nickname>

It has to be accessed usin aliasing only.
'''
