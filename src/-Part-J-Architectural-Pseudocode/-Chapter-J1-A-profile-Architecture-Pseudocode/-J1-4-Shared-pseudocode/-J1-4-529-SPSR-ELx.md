##### ​J1.4.529 SPSR_ELx

##### J1.4.529 SPSR_ELx

<div>

    // SPSR_ELx - accessor
    // ===================
    accessor SPSR_ELx() <=> value :  bits(64)
    begin
        getter
            var result : bits(64);
            case PSTATE.EL of
                when EL1  => result = SPSR_EL1()[63:0];
                when EL2  => result = SPSR_EL2()[63:0];
                when EL3  => result = SPSR_EL3()[63:0];
                otherwise => unreachable;
            end;
            return result;
        end;
        setter
            case PSTATE.EL of
                when EL1   => SPSR_EL1()[63:0] = value[63:0];
                when EL2   => SPSR_EL2()[63:0] = value[63:0];
                when EL3   => SPSR_EL3()[63:0] = value[63:0];
                otherwise  => unreachable;
            end;
        end;
    end;

</div>
