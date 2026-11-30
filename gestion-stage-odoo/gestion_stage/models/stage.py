from odoo import models, fields, api

# =========================
# DEMANDE DE STAGE
# =========================
class StageDemande(models.Model):
    _name = 'stage.demande'
    _description = 'Demande de stage'

    name = fields.Char(
        string="Référence",
        readonly=True,
        default="Nouveau",
        copy=False
    )
    etudiant = fields.Char(string="Étudiant", required=True)

    type_stage = fields.Selection([
        ('initiation', 'Stage d’initiation'),
        ('pfa', 'Stage PFA'),
        ('pfe', 'Stage PFE'),
    ], string="Type de stage", required=True)

    date_debut = fields.Date(string="Date début")
    date_fin = fields.Date(string="Date fin")

    state = fields.Selection([
    ('draft', 'Brouillon'),
    ('validated', 'Validée'),
    ('convention', 'Convention créée'),
    ('done', 'Terminée'),
    ('refused', 'Refusée'),
], string="Statut", default='draft')

    convention_id = fields.Many2one(
    'stage.convention',
    string="Convention",
    readonly=True
)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Nouveau') == 'Nouveau':
                vals['name'] = self.env['ir.sequence'].next_by_code('stage.demande') or 'DST-0001'
        return super(StageDemande, self).create(vals_list)

    # Boutons
    def action_validate(self):
        self.state = 'validated'

    def action_done(self):
        self.state = 'done'


# =========================
# CONVENTION DE STAGE
# =========================

class StageConvention(models.Model):
    _name = 'stage.convention'
    _description = 'Convention de stage'

    name = fields.Char(
        string="Référence de la convention",
        readonly=True,
        default="Nouveau",
        copy=False
    )

    entreprise = fields.Char(string="Entreprise", required=True)
    encadrant = fields.Char(string="Encadrant")
    date_debut = fields.Date(string="Date début")
    date_fin = fields.Date(string="Date fin")

    # On sélectionne des demandes EXISTANTES et VALIDÉES
    demande_ids = fields.Many2many(
        'stage.demande',
        string="Demandes associées",
        domain=[('state', '=', 'validated')]
    )

    # Référence automatique
    @api.model_create_multi
    def create(self, vals_list):
        conventions = super(StageConvention, self).create(vals_list)

        for convention in conventions:
        # Générer la référence automatiquement
            if convention.name == 'Nouveau':
                convention.name = self.env['ir.sequence'].next_by_code(
                    'stage.convention'
                ) or 'CONV-0001'

        # Mettre à jour les demandes liées
        for demande in convention.demande_ids:
            demande.convention_id = convention.id
            demande.state = 'convention'

        return conventions


    def write(self, vals):
        res = super(StageConvention, self).write(vals)

        for convention in self:
            for demande in convention.demande_ids:
                demande.convention_id = convention.id
                demande.state = 'convention'

        return res

