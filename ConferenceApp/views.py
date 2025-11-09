from django.shortcuts import render
from .models import Conference
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .forms import ConferenceModel
from .models import Submission
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
# Create your views here.
def all_conferences(req):
    conferences=Conference.objects.all()
    return render(req,"conference/liste.html",{"liste":conferences})


class ConferenceList(ListView):
    model = Conference
    context_object_name = 'liste'
    ordering = ['start_date']  # Trier par date de début croissante
    template_name = 'conference/liste.html'

class ConferenceDetails(DetailView):
    model = Conference
    context_object_name = 'conference'
    template_name = 'conference/details.html'

class ConferenceCreate(LoginRequiredMixin,CreateView):
    model = Conference
    template_name = 'conference/conference_form.html'
    #fields = "__all__"
    success_url = reverse_lazy("conference_liste")  # Rediriger vers la liste des conférences après création
    form_class = ConferenceModel
class ConferenceUpdate(LoginRequiredMixin, UpdateView):
    model = Conference
    template_name = 'conference/conference_form.html'
    #fields = "__all__"
    form_class = ConferenceModel
    success_url = reverse_lazy("conference_liste")  # Rediriger vers la liste des conférences après mise à jour
class ConferenceDelete(DeleteView):
    model = Conference
    template_name = 'conference/conference_confirm_delete.html'
    fields = "__all__"
    success_url = reverse_lazy("conference_liste")  # Rediriger vers la liste des conférences après suppression

class SubmissionList(LoginRequiredMixin, ListView):
    model = Submission
    context_object_name = 'submissions'
    template_name = 'submission/submission_liste.html'

    def get_queryset(self):
        # Récupérer conference_id depuis l'URL
        conference_id = self.kwargs.get('conference_id')
        user = self.request.user

        if not conference_id:
            raise Http404("La conférence spécifiée est introuvable.")

        # Récupérer les soumissions associées à cette conférence
        qs = Submission.objects.filter(conference__conference_id=conference_id)

        # Si aucune soumission n'est trouvée, afficher un message de debug
        if not qs.exists():
            print(f"[DEBUG] Aucune soumission trouvée pour l'utilisateur {user} et la conférence {conference_id}")

        return qs

    def get_context_data(self, **kwargs):
        # Récupérer l'objet de la conférence et l'ajouter au contexte
        context = super().get_context_data(**kwargs)
        conference_id = self.kwargs.get('conference_id')
        try:
            context['conference'] = Conference.objects.get(conference_id=conference_id)
        except Conference.DoesNotExist:
            raise Http404("La conférence spécifiée n'existe pas.")
        return context
class SubmissionDetails(LoginRequiredMixin, DetailView):
    model = Submission
    context_object_name = 'submission'
    template_name = 'submission/detail.html'

    def get_queryset(self):
        conference_id = self.kwargs.get('conference_id')
        pk = self.kwargs.get('pk')

        if not conference_id or not pk:
            raise Http404("La soumission ou la conférence spécifiée est introuvable.")

        return Submission.objects.filter(conference__conference_id=conference_id, submission_id=pk)

class SubmissionCreate(LoginRequiredMixin, CreateView):
    model = Submission
    template_name = 'submission/form.html'
    fields = ['title', 'abstract', 'keywords', 'paper']

class SubmissionCreate(LoginRequiredMixin, CreateView):
    model = Submission
    template_name = 'submission/form.html'
    fields = ['title', 'abstract', 'keywords', 'paper']

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # On injecte conference et user AVANT validation
        conference_id = self.kwargs.get('conference_id')
        try:
            conference = Conference.objects.get(conference_id=conference_id)
        except Conference.DoesNotExist:
            raise Http404("La conférence spécifiée est introuvable.")

        form.instance.conference = conference
        form.instance.user = self.request.user
        return form

    def get_success_url(self):
        return reverse_lazy('submission_liste', kwargs={'conference_id': self.kwargs['conference_id']})
    

class SubmissionUpdate(UpdateView):
    model = Submission
    fields = ['title', 'abstract', 'keywords', 'paper']  # Champs modifiables
    template_name = 'submission/update_submission.html'
    success_url = reverse_lazy('submission_list')  # Redirection après modification

    def dispatch(self, request, *args, **kwargs):
        submission = self.get_object()
        if submission.status in ['Accepted', 'Rejected']:
            messages.warning(request, "Cette soumission ne peut pas être modifiée car elle est déjà acceptée ou rejetée.")
            return redirect('submission_list')
        return super().dispatch(request, *args, **kwargs)