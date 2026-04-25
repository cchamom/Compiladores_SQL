# Generated from c:/Users/Christian Chamo/Desktop/UMG/7to.Semestre/Compiladores/TareaSQL/TareaSQL.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,25,133,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,1,0,1,0,
        1,1,1,1,1,1,1,1,1,1,3,1,34,8,1,1,1,3,1,37,8,1,1,1,3,1,40,8,1,1,1,
        3,1,43,8,1,1,2,1,2,3,2,47,8,2,1,2,1,2,1,2,3,2,52,8,2,1,3,1,3,1,3,
        5,3,57,8,3,10,3,12,3,60,9,3,1,3,3,3,63,8,3,1,4,1,4,1,4,3,4,68,8,
        4,1,5,1,5,1,5,5,5,73,8,5,10,5,12,5,76,9,5,1,6,3,6,79,8,6,1,6,1,6,
        1,6,1,6,1,6,1,7,4,7,87,8,7,11,7,12,7,88,1,8,1,8,1,8,1,8,1,8,3,8,
        96,8,8,3,8,98,8,8,1,9,1,9,1,9,1,9,1,9,5,9,105,8,9,10,9,12,9,108,
        9,9,1,10,1,10,1,10,1,10,1,10,5,10,115,8,10,10,10,12,10,118,9,10,
        1,10,1,10,1,11,1,11,1,12,1,12,3,12,126,8,12,1,12,1,12,1,12,3,12,
        131,8,12,1,12,0,0,13,0,2,4,6,8,10,12,14,16,18,20,22,24,0,3,2,0,7,
        7,9,10,1,0,14,15,1,0,22,24,137,0,26,1,0,0,0,2,28,1,0,0,0,4,46,1,
        0,0,0,6,62,1,0,0,0,8,64,1,0,0,0,10,69,1,0,0,0,12,78,1,0,0,0,14,86,
        1,0,0,0,16,90,1,0,0,0,18,99,1,0,0,0,20,109,1,0,0,0,22,121,1,0,0,
        0,24,125,1,0,0,0,26,27,3,2,1,0,27,1,1,0,0,0,28,29,5,4,0,0,29,30,
        3,6,3,0,30,31,5,3,0,0,31,33,3,10,5,0,32,34,3,14,7,0,33,32,1,0,0,
        0,33,34,1,0,0,0,34,36,1,0,0,0,35,37,3,16,8,0,36,35,1,0,0,0,36,37,
        1,0,0,0,37,39,1,0,0,0,38,40,3,18,9,0,39,38,1,0,0,0,39,40,1,0,0,0,
        40,42,1,0,0,0,41,43,3,20,10,0,42,41,1,0,0,0,42,43,1,0,0,0,43,3,1,
        0,0,0,44,45,5,24,0,0,45,47,5,19,0,0,46,44,1,0,0,0,46,47,1,0,0,0,
        47,48,1,0,0,0,48,51,5,24,0,0,49,50,5,6,0,0,50,52,5,24,0,0,51,49,
        1,0,0,0,51,52,1,0,0,0,52,5,1,0,0,0,53,58,3,4,2,0,54,55,5,21,0,0,
        55,57,3,4,2,0,56,54,1,0,0,0,57,60,1,0,0,0,58,56,1,0,0,0,58,59,1,
        0,0,0,59,63,1,0,0,0,60,58,1,0,0,0,61,63,5,1,0,0,62,53,1,0,0,0,62,
        61,1,0,0,0,63,7,1,0,0,0,64,67,5,24,0,0,65,66,5,6,0,0,66,68,5,24,
        0,0,67,65,1,0,0,0,67,68,1,0,0,0,68,9,1,0,0,0,69,74,3,8,4,0,70,71,
        5,21,0,0,71,73,3,8,4,0,72,70,1,0,0,0,73,76,1,0,0,0,74,72,1,0,0,0,
        74,75,1,0,0,0,75,11,1,0,0,0,76,74,1,0,0,0,77,79,7,0,0,0,78,77,1,
        0,0,0,78,79,1,0,0,0,79,80,1,0,0,0,80,81,5,8,0,0,81,82,3,8,4,0,82,
        83,5,16,0,0,83,84,3,24,12,0,84,13,1,0,0,0,85,87,3,12,6,0,86,85,1,
        0,0,0,87,88,1,0,0,0,88,86,1,0,0,0,88,89,1,0,0,0,89,15,1,0,0,0,90,
        91,5,5,0,0,91,97,3,24,12,0,92,96,5,17,0,0,93,94,5,18,0,0,94,96,3,
        24,12,0,95,92,1,0,0,0,95,93,1,0,0,0,96,98,1,0,0,0,97,95,1,0,0,0,
        97,98,1,0,0,0,98,17,1,0,0,0,99,100,5,12,0,0,100,101,5,13,0,0,101,
        106,3,6,3,0,102,103,5,21,0,0,103,105,3,4,2,0,104,102,1,0,0,0,105,
        108,1,0,0,0,106,104,1,0,0,0,106,107,1,0,0,0,107,19,1,0,0,0,108,106,
        1,0,0,0,109,110,5,11,0,0,110,111,5,13,0,0,111,116,3,6,3,0,112,113,
        5,21,0,0,113,115,3,4,2,0,114,112,1,0,0,0,115,118,1,0,0,0,116,114,
        1,0,0,0,116,117,1,0,0,0,117,119,1,0,0,0,118,116,1,0,0,0,119,120,
        7,1,0,0,120,21,1,0,0,0,121,122,7,2,0,0,122,23,1,0,0,0,123,126,3,
        22,11,0,124,126,3,4,2,0,125,123,1,0,0,0,125,124,1,0,0,0,126,127,
        1,0,0,0,127,130,5,2,0,0,128,131,3,22,11,0,129,131,3,4,2,0,130,128,
        1,0,0,0,130,129,1,0,0,0,131,25,1,0,0,0,18,33,36,39,42,46,51,58,62,
        67,74,78,88,95,97,106,116,125,130
    ]

class TareaSQLParser ( Parser ):

    grammarFileName = "TareaSQL.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'*'", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "'.'", "';'", "','" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "OPERADOR", "FROM", "SELECT", 
                      "WHERE", "AS", "INNER", "JOIN", "LEFT", "RIGHT", "ORDER", 
                      "GROUP", "BY", "ASC", "DESC", "ON", "AND", "OR", "PUNTO", 
                      "PUNTOCOMA", "COMA", "STRING", "NUMERO", "ID", "WS" ]

    RULE_start = 0
    RULE_select = 1
    RULE_campo = 2
    RULE_campos = 3
    RULE_tabla = 4
    RULE_tablas = 5
    RULE_join = 6
    RULE_joins = 7
    RULE_where = 8
    RULE_groupby = 9
    RULE_orderby = 10
    RULE_valor = 11
    RULE_condicion = 12

    ruleNames =  [ "start", "select", "campo", "campos", "tabla", "tablas", 
                   "join", "joins", "where", "groupby", "orderby", "valor", 
                   "condicion" ]

    EOF = Token.EOF
    T__0=1
    OPERADOR=2
    FROM=3
    SELECT=4
    WHERE=5
    AS=6
    INNER=7
    JOIN=8
    LEFT=9
    RIGHT=10
    ORDER=11
    GROUP=12
    BY=13
    ASC=14
    DESC=15
    ON=16
    AND=17
    OR=18
    PUNTO=19
    PUNTOCOMA=20
    COMA=21
    STRING=22
    NUMERO=23
    ID=24
    WS=25

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class StartContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def select(self):
            return self.getTypedRuleContext(TareaSQLParser.SelectContext,0)


        def getRuleIndex(self):
            return TareaSQLParser.RULE_start

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStart" ):
                listener.enterStart(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStart" ):
                listener.exitStart(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStart" ):
                return visitor.visitStart(self)
            else:
                return visitor.visitChildren(self)




    def start(self):

        localctx = TareaSQLParser.StartContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_start)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 26
            self.select()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SelectContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SELECT(self):
            return self.getToken(TareaSQLParser.SELECT, 0)

        def campos(self):
            return self.getTypedRuleContext(TareaSQLParser.CamposContext,0)


        def FROM(self):
            return self.getToken(TareaSQLParser.FROM, 0)

        def tablas(self):
            return self.getTypedRuleContext(TareaSQLParser.TablasContext,0)


        def joins(self):
            return self.getTypedRuleContext(TareaSQLParser.JoinsContext,0)


        def where(self):
            return self.getTypedRuleContext(TareaSQLParser.WhereContext,0)


        def groupby(self):
            return self.getTypedRuleContext(TareaSQLParser.GroupbyContext,0)


        def orderby(self):
            return self.getTypedRuleContext(TareaSQLParser.OrderbyContext,0)


        def getRuleIndex(self):
            return TareaSQLParser.RULE_select

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSelect" ):
                listener.enterSelect(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSelect" ):
                listener.exitSelect(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSelect" ):
                return visitor.visitSelect(self)
            else:
                return visitor.visitChildren(self)




    def select(self):

        localctx = TareaSQLParser.SelectContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_select)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 28
            self.match(TareaSQLParser.SELECT)
            self.state = 29
            self.campos()
            self.state = 30
            self.match(TareaSQLParser.FROM)
            self.state = 31
            self.tablas()
            self.state = 33
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1920) != 0):
                self.state = 32
                self.joins()


            self.state = 36
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==5:
                self.state = 35
                self.where()


            self.state = 39
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==12:
                self.state = 38
                self.groupby()


            self.state = 42
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==11:
                self.state = 41
                self.orderby()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CampoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(TareaSQLParser.ID)
            else:
                return self.getToken(TareaSQLParser.ID, i)

        def PUNTO(self):
            return self.getToken(TareaSQLParser.PUNTO, 0)

        def AS(self):
            return self.getToken(TareaSQLParser.AS, 0)

        def getRuleIndex(self):
            return TareaSQLParser.RULE_campo

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCampo" ):
                listener.enterCampo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCampo" ):
                listener.exitCampo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCampo" ):
                return visitor.visitCampo(self)
            else:
                return visitor.visitChildren(self)




    def campo(self):

        localctx = TareaSQLParser.CampoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_campo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 46
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
            if la_ == 1:
                self.state = 44
                self.match(TareaSQLParser.ID)
                self.state = 45
                self.match(TareaSQLParser.PUNTO)


            self.state = 48
            self.match(TareaSQLParser.ID)
            self.state = 51
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==6:
                self.state = 49
                self.match(TareaSQLParser.AS)
                self.state = 50
                self.match(TareaSQLParser.ID)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CamposContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def campo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(TareaSQLParser.CampoContext)
            else:
                return self.getTypedRuleContext(TareaSQLParser.CampoContext,i)


        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(TareaSQLParser.COMA)
            else:
                return self.getToken(TareaSQLParser.COMA, i)

        def getRuleIndex(self):
            return TareaSQLParser.RULE_campos

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCampos" ):
                listener.enterCampos(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCampos" ):
                listener.exitCampos(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCampos" ):
                return visitor.visitCampos(self)
            else:
                return visitor.visitChildren(self)




    def campos(self):

        localctx = TareaSQLParser.CamposContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_campos)
        try:
            self.state = 62
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [24]:
                self.enterOuterAlt(localctx, 1)
                self.state = 53
                self.campo()
                self.state = 58
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,6,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 54
                        self.match(TareaSQLParser.COMA)
                        self.state = 55
                        self.campo() 
                    self.state = 60
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,6,self._ctx)

                pass
            elif token in [1]:
                self.enterOuterAlt(localctx, 2)
                self.state = 61
                self.match(TareaSQLParser.T__0)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TablaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(TareaSQLParser.ID)
            else:
                return self.getToken(TareaSQLParser.ID, i)

        def AS(self):
            return self.getToken(TareaSQLParser.AS, 0)

        def getRuleIndex(self):
            return TareaSQLParser.RULE_tabla

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTabla" ):
                listener.enterTabla(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTabla" ):
                listener.exitTabla(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTabla" ):
                return visitor.visitTabla(self)
            else:
                return visitor.visitChildren(self)




    def tabla(self):

        localctx = TareaSQLParser.TablaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_tabla)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 64
            self.match(TareaSQLParser.ID)
            self.state = 67
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==6:
                self.state = 65
                self.match(TareaSQLParser.AS)
                self.state = 66
                self.match(TareaSQLParser.ID)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TablasContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def tabla(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(TareaSQLParser.TablaContext)
            else:
                return self.getTypedRuleContext(TareaSQLParser.TablaContext,i)


        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(TareaSQLParser.COMA)
            else:
                return self.getToken(TareaSQLParser.COMA, i)

        def getRuleIndex(self):
            return TareaSQLParser.RULE_tablas

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTablas" ):
                listener.enterTablas(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTablas" ):
                listener.exitTablas(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTablas" ):
                return visitor.visitTablas(self)
            else:
                return visitor.visitChildren(self)




    def tablas(self):

        localctx = TareaSQLParser.TablasContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_tablas)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 69
            self.tabla()
            self.state = 74
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==21:
                self.state = 70
                self.match(TareaSQLParser.COMA)
                self.state = 71
                self.tabla()
                self.state = 76
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class JoinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def JOIN(self):
            return self.getToken(TareaSQLParser.JOIN, 0)

        def tabla(self):
            return self.getTypedRuleContext(TareaSQLParser.TablaContext,0)


        def ON(self):
            return self.getToken(TareaSQLParser.ON, 0)

        def condicion(self):
            return self.getTypedRuleContext(TareaSQLParser.CondicionContext,0)


        def INNER(self):
            return self.getToken(TareaSQLParser.INNER, 0)

        def LEFT(self):
            return self.getToken(TareaSQLParser.LEFT, 0)

        def RIGHT(self):
            return self.getToken(TareaSQLParser.RIGHT, 0)

        def getRuleIndex(self):
            return TareaSQLParser.RULE_join

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterJoin" ):
                listener.enterJoin(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitJoin" ):
                listener.exitJoin(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitJoin" ):
                return visitor.visitJoin(self)
            else:
                return visitor.visitChildren(self)




    def join(self):

        localctx = TareaSQLParser.JoinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_join)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 78
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1664) != 0):
                self.state = 77
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1664) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


            self.state = 80
            self.match(TareaSQLParser.JOIN)
            self.state = 81
            self.tabla()
            self.state = 82
            self.match(TareaSQLParser.ON)
            self.state = 83
            self.condicion()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class JoinsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def join(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(TareaSQLParser.JoinContext)
            else:
                return self.getTypedRuleContext(TareaSQLParser.JoinContext,i)


        def getRuleIndex(self):
            return TareaSQLParser.RULE_joins

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterJoins" ):
                listener.enterJoins(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitJoins" ):
                listener.exitJoins(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitJoins" ):
                return visitor.visitJoins(self)
            else:
                return visitor.visitChildren(self)




    def joins(self):

        localctx = TareaSQLParser.JoinsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_joins)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 86 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 85
                self.join()
                self.state = 88 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 1920) != 0)):
                    break

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WhereContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WHERE(self):
            return self.getToken(TareaSQLParser.WHERE, 0)

        def condicion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(TareaSQLParser.CondicionContext)
            else:
                return self.getTypedRuleContext(TareaSQLParser.CondicionContext,i)


        def AND(self):
            return self.getToken(TareaSQLParser.AND, 0)

        def OR(self):
            return self.getToken(TareaSQLParser.OR, 0)

        def getRuleIndex(self):
            return TareaSQLParser.RULE_where

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWhere" ):
                listener.enterWhere(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWhere" ):
                listener.exitWhere(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhere" ):
                return visitor.visitWhere(self)
            else:
                return visitor.visitChildren(self)




    def where(self):

        localctx = TareaSQLParser.WhereContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_where)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 90
            self.match(TareaSQLParser.WHERE)
            self.state = 91
            self.condicion()
            self.state = 97
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==17 or _la==18:
                self.state = 95
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [17]:
                    self.state = 92
                    self.match(TareaSQLParser.AND)
                    pass
                elif token in [18]:
                    self.state = 93
                    self.match(TareaSQLParser.OR)
                    self.state = 94
                    self.condicion()
                    pass
                else:
                    raise NoViableAltException(self)



        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class GroupbyContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def GROUP(self):
            return self.getToken(TareaSQLParser.GROUP, 0)

        def BY(self):
            return self.getToken(TareaSQLParser.BY, 0)

        def campos(self):
            return self.getTypedRuleContext(TareaSQLParser.CamposContext,0)


        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(TareaSQLParser.COMA)
            else:
                return self.getToken(TareaSQLParser.COMA, i)

        def campo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(TareaSQLParser.CampoContext)
            else:
                return self.getTypedRuleContext(TareaSQLParser.CampoContext,i)


        def getRuleIndex(self):
            return TareaSQLParser.RULE_groupby

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterGroupby" ):
                listener.enterGroupby(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitGroupby" ):
                listener.exitGroupby(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGroupby" ):
                return visitor.visitGroupby(self)
            else:
                return visitor.visitChildren(self)




    def groupby(self):

        localctx = TareaSQLParser.GroupbyContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_groupby)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 99
            self.match(TareaSQLParser.GROUP)
            self.state = 100
            self.match(TareaSQLParser.BY)
            self.state = 101
            self.campos()
            self.state = 106
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==21:
                self.state = 102
                self.match(TareaSQLParser.COMA)
                self.state = 103
                self.campo()
                self.state = 108
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OrderbyContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ORDER(self):
            return self.getToken(TareaSQLParser.ORDER, 0)

        def BY(self):
            return self.getToken(TareaSQLParser.BY, 0)

        def campos(self):
            return self.getTypedRuleContext(TareaSQLParser.CamposContext,0)


        def ASC(self):
            return self.getToken(TareaSQLParser.ASC, 0)

        def DESC(self):
            return self.getToken(TareaSQLParser.DESC, 0)

        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(TareaSQLParser.COMA)
            else:
                return self.getToken(TareaSQLParser.COMA, i)

        def campo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(TareaSQLParser.CampoContext)
            else:
                return self.getTypedRuleContext(TareaSQLParser.CampoContext,i)


        def getRuleIndex(self):
            return TareaSQLParser.RULE_orderby

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOrderby" ):
                listener.enterOrderby(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOrderby" ):
                listener.exitOrderby(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOrderby" ):
                return visitor.visitOrderby(self)
            else:
                return visitor.visitChildren(self)




    def orderby(self):

        localctx = TareaSQLParser.OrderbyContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_orderby)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 109
            self.match(TareaSQLParser.ORDER)
            self.state = 110
            self.match(TareaSQLParser.BY)
            self.state = 111
            self.campos()

            self.state = 116
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==21:
                self.state = 112
                self.match(TareaSQLParser.COMA)
                self.state = 113
                self.campo()
                self.state = 118
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 119
            _la = self._input.LA(1)
            if not(_la==14 or _la==15):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(TareaSQLParser.ID, 0)

        def NUMERO(self):
            return self.getToken(TareaSQLParser.NUMERO, 0)

        def STRING(self):
            return self.getToken(TareaSQLParser.STRING, 0)

        def getRuleIndex(self):
            return TareaSQLParser.RULE_valor

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterValor" ):
                listener.enterValor(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitValor" ):
                listener.exitValor(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValor" ):
                return visitor.visitValor(self)
            else:
                return visitor.visitChildren(self)




    def valor(self):

        localctx = TareaSQLParser.ValorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_valor)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 121
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 29360128) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CondicionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def OPERADOR(self):
            return self.getToken(TareaSQLParser.OPERADOR, 0)

        def valor(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(TareaSQLParser.ValorContext)
            else:
                return self.getTypedRuleContext(TareaSQLParser.ValorContext,i)


        def campo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(TareaSQLParser.CampoContext)
            else:
                return self.getTypedRuleContext(TareaSQLParser.CampoContext,i)


        def getRuleIndex(self):
            return TareaSQLParser.RULE_condicion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCondicion" ):
                listener.enterCondicion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCondicion" ):
                listener.exitCondicion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondicion" ):
                return visitor.visitCondicion(self)
            else:
                return visitor.visitChildren(self)




    def condicion(self):

        localctx = TareaSQLParser.CondicionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_condicion)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 125
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,16,self._ctx)
            if la_ == 1:
                self.state = 123
                self.valor()
                pass

            elif la_ == 2:
                self.state = 124
                self.campo()
                pass


            self.state = 127
            self.match(TareaSQLParser.OPERADOR)
            self.state = 130
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,17,self._ctx)
            if la_ == 1:
                self.state = 128
                self.valor()
                pass

            elif la_ == 2:
                self.state = 129
                self.campo()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





