"""
Map every survey question of every programme at random, as QA would under
Surveys > Forms & Mapping: internship and exit questions to the programme's
GAs, alumni and employer questions to its POs. Every GA and every PO gets at
least one question, so none is left without survey data; the remaining
questions are spread at random.

Each upload counts under the mapping saved with it, so --snapshots also
rewrites the uploads' saved mapping, and the results use the new mapping.

    python simulation/map_surveys.py               # map the questions
    python simulation/map_surveys.py --snapshots   # ... and use it for the uploaded responses
"""
import argparse
import random

import sim_common as sc

SEED = 20261216


def random_mapping(rng, question_count, targets):
    """{question no: target}: each target at least once (while questions last), the rest at random."""
    questions = list(range(1, question_count + 1))
    rng.shuffle(questions)
    order = list(targets)
    rng.shuffle(order)
    mapping = {}
    for no, target in zip(questions, order):
        mapping[no] = target
    for no in questions[len(order):]:
        mapping[no] = rng.choice(targets)
    return dict(sorted(mapping.items()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--snapshots', action='store_true', help='also apply the new mapping to uploaded responses')
    ap.add_argument('--db')
    args = ap.parse_args()
    sc.setup_django(args.db)
    from django.db import transaction
    from core.models import GraduateAttribute, Program, SurveyMapping, SurveyUpload
    from core.surveys import SURVEY_FORMS, current_mapping

    rng = random.Random(SEED)
    with transaction.atomic():
        for program in Program.objects.order_by('code'):
            gas = sorted(GraduateAttribute.objects.filter(program=program).values_list('ga_id', flat=True),
                         key=lambda g: int(g.rsplit('-', 1)[-1]) if g.rsplit('-', 1)[-1].isdigit() else 0)
            pos = sorted(program.objectives.values_list('code', flat=True), key=lambda c: int(''.join(filter(str.isdigit, c)) or 0))
            for form_type, form in SURVEY_FORMS.items():
                targets = gas if form['usedFor'] == 'GA' else pos
                if not targets:
                    continue
                mapping = random_mapping(rng, len(form['questions']), targets)
                for no, target in mapping.items():
                    SurveyMapping.objects.update_or_create(
                        program=program, form_type=form_type, question_no=no, defaults={'target': target})
                short = {no: t.rsplit('-', 1)[-1] if form['usedFor'] == 'GA' else t for no, t in mapping.items()}
                print(f'{program.code} {form_type:10} {short}')

        if args.snapshots:
            for upload in SurveyUpload.objects.all():
                upload.mapping_snapshot = {
                    code: {str(k): v for k, v in current_mapping(Program.objects.get(code__iexact=code), upload.form_type).items() if v}
                    for code in (upload.mapping_snapshot or {})
                }
                upload.save(update_fields=['mapping_snapshot'])
                print(f'  {upload.file_name}: now counts under the new mapping')


if __name__ == '__main__':
    main()
