##### ​J1.2.474 DecodeESR_ELx_EC

##### J1.2.474 DecodeESR_ELx_EC

<div>

    // DecodeESR_ELx_EC()
    // ==================
    // Decode the Exception Class reported by ESR_ELx.
    func DecodeESR_ELx_EC(el : bits(2)) => Exception
    begin
        assert el IN {EL1, EL2, EL3};
        let ec : bits(6) = ESR_EL(el).EC;
        case ec of
            when ‘000000’                        => return Exception_Uncategorized;
            when ‘000001’                        => return Exception_WFxTrap;
            when ‘000011’                        => return Exception_CP15RTTrap;
            when ‘000100’                        => return Exception_CP15RRTTrap;
            when ‘000101’                        => return Exception_CP14RTTrap;
            when ‘000110’                        => return Exception_CP14DTTrap;
            when ‘000111’                        => return Exception_AdvSIMDFPAccessTrap;
            when ‘001000’ where el == EL2        => return Exception_FPIDTrap;
            when ‘001001’                        => return Exception_PACTrap;
            when ‘001010’                        => return Exception_OtherTrap;
            when ‘001100’                        => return Exception_CP14RRTTrap;
            when ‘001101’                        => return Exception_BranchTarget;
            when ‘001110’                        => return Exception_IllegalState;
            when ‘010001’ where el IN {EL1, EL2} => return Exception_SupervisorCall;
            when ‘010010’ where el == EL2        => return Exception_HypervisorCall;
            when ‘010011’ where el IN {EL2, EL3} => return Exception_MonitorCall;
            when ‘010100’                        => return Exception_SystemRegister128Trap;
            when ‘010101’                        => return Exception_SupervisorCall;
            when ‘010110’ where el IN {EL2, EL3} => return Exception_HypervisorCall;
            when ‘010111’ where el IN {EL2, EL3} => return Exception_MonitorCall;
            when ‘011000’                        => return Exception_SystemRegisterTrap;
            when ‘011001’                        => return Exception_SVEAccessTrap;
            when ‘011010’ where el IN {EL1, EL2} => return Exception_ERetTrap;
            when ‘011100’                        => return Exception_PACFail;
            when ‘011101’                        => return Exception_SMEAccessTrap;
            when ‘011110’ where el == EL3        => return Exception_GPC;
            when ‘011111’ where el == EL3        => return Exception_ImpDefEL3;
            when ‘10000x’                        => return Exception_InstructionAbort;
            when ‘100010’                        => return Exception_PCAlignment;
            when ‘10010x’                        => return Exception_DataAbort;
            when ‘100110’                        => return Exception_SPAlignment;
            when ‘100111’                        => return Exception_MemCpyMemSet;
            when ‘101000’ where el IN {EL1, EL2} => return Exception_FPTrappedException;
            when ‘101100’                        => return Exception_FPTrappedException;
            when ‘101101’                        => return Exception_GCSFail;
            when ‘101111’                        => return Exception_SError;
            when ‘11000x’ where el IN {EL1, EL2} => return Exception_Breakpoint;
            when ‘11001x’ where el IN {EL1, EL2} => return Exception_SoftwareStep;
            when ‘11010x’ where el IN {EL1, EL2} => return Exception_Watchpoint;
            when ‘111000’ where el IN {EL1, EL2} => return Exception_SoftwareBreakpoint;
            when ‘111010’ where el == EL2        => return Exception_VectorCatch;
            when ‘111100’                        => return Exception_SoftwareBreakpoint;
            when ‘111101’                        => return Exception_Profiling;
            otherwise                            => unreachable;
        end;
    end;

</div>
