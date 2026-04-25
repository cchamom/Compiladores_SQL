# Generated from c:/Users/Christian Chamo/Desktop/UMG/7to.Semestre/Compiladores/TareaSQL/TareaSQL.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .TareaSQLParser import TareaSQLParser
else:
    from TareaSQLParser import TareaSQLParser

# This class defines a complete generic visitor for a parse tree produced by TareaSQLParser.

class TareaSQLVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by TareaSQLParser#start.
    def visitStart(self, ctx:TareaSQLParser.StartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#select.
    def visitSelect(self, ctx:TareaSQLParser.SelectContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#campo.
    def visitCampo(self, ctx:TareaSQLParser.CampoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#campos.
    def visitCampos(self, ctx:TareaSQLParser.CamposContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#tabla.
    def visitTabla(self, ctx:TareaSQLParser.TablaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#tablas.
    def visitTablas(self, ctx:TareaSQLParser.TablasContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#join.
    def visitJoin(self, ctx:TareaSQLParser.JoinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#joins.
    def visitJoins(self, ctx:TareaSQLParser.JoinsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#where.
    def visitWhere(self, ctx:TareaSQLParser.WhereContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#groupby.
    def visitGroupby(self, ctx:TareaSQLParser.GroupbyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#orderby.
    def visitOrderby(self, ctx:TareaSQLParser.OrderbyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#valor.
    def visitValor(self, ctx:TareaSQLParser.ValorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by TareaSQLParser#condicion.
    def visitCondicion(self, ctx:TareaSQLParser.CondicionContext):
        return self.visitChildren(ctx)



del TareaSQLParser