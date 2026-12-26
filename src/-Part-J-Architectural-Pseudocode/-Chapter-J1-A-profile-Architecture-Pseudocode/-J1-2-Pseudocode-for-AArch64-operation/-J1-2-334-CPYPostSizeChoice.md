##### ​J1.2.334 CPYPostSizeChoice

##### J1.2.334 CPYPostSizeChoice

<div>

    // CPYPostSizeChoice()
    // ===================
    // Returns the size of the copy that is performed by the CPYE* instructions for this
    // implementation given the parameters of the destination, source and size of the copy.
    impdef func CPYPostSizeChoice(memcpy : CPYParams) => integer
    begin
        return ARBITRARY : integer;
    end;

</div>
